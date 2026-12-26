# What a fresh endpoint correction buys on a fixed law

## Decision

On the [actual filled order (28)](https://github.com/amcnamara/research-complexity/blob/02d14552902c09075c57d8235b0511002d6b5868/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign/filled.md#a-positive-counter-for-unused-bits), at small program information, the best total endpoint loss on **each given pair law** is
```math
1-\Delta_s+o(1),\qquad
\Delta_s=\max_{T}\big(\Pr[T(y)=1]-\Pr[T(z)=1]\big). \qquad (1)
```
The maximum uses a **single** positive ballot test $T$ of price at most $s$, including constants. Here $y,z$ are the yes and no words of the pair. The additional cost of implementing a correction attaining (1) is one such test, with a coefficient of at most the supplied run count. In the reverse direction, one cut of the correction itself suffices at the **same price**. The proof needs neither a hard law nor joint cut tests with the predictor.

For a point mass, some bit is one in the yes word and zero in the no word by monotonicity. Just this raw wire pays the full correction. Many pairs on **one weight** are also easy. For a ballot with an ordinary circuit of size $t$ on $m$ bits, use dual rails with each input complement obtained by testing if all other inputs together have weight at least the promised weight. All pairs on that layer are covered with $`O(t+m^3)`$ positive gates. A mixture on just **two weights** can behave differently even when each pair still differs by a single swap.

## Timing, ranges and price

Assume at every large length $n$ one polynomial-size exact K3 circuit with $q$ NOTs and $`P=2^q=n^{1-o(1)}=o(n)`$. Use precisely [the previous host and scales (27)](https://github.com/amcnamara/research-complexity/blob/02d14552902c09075c57d8235b0511002d6b5868/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign/filled.md#source-and-conclusion) and [the trial (19)](https://github.com/amcnamara/research-complexity/blob/02d14552902c09075c57d8235b0511002d6b5868/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign/information.md#experiment) with one current cell. Gates are binary AND and OR, unary NOT charged also on input wires, free constants, wires and reuse. Positive means no NOTs. The nonuniform constructions concern sizes only.

In brief, set $`p=m+1`$, $`b=p^3`$ and $`H=\Theta(n/b)`$, with both $p$ and $H$ growing at least as fixed positive powers of $n$. The signed construction (28) costs polynomial size and at most $`q+O(1)`$ NOTs. Use one opposed branch pair. The program $`\Sigma`$ gives independent uniform injections of the enable and $m$ data roles into different size-$p$ buckets among the $b$ slots of each cell. The program is encoded on graph pins. The array $X$ comprises the physical data edges.

* A channel given $`\Sigma`$ sends a finite $V$ specifying one increasing $`U_V(X)\in[0,W]`$. Use $`W=o(n)`$. The proof even permits $`W\le n`$. The channel, predictor and comparisons may be chosen for the law. Only the information in $V$ about the program is charged. No predictor may learn the measured index or program through another channel.
* Select a uniform cell $i$. Earlier cells are all high except for their actual enable positions and later ones are empty. Given $`J=(i,V,\Sigma_{\lt i})`$, independently resample the current program from its conditional distribution and reserve its enable position low. If the actual injection uses this position, the trial collides and has zero loss.
* Use rank $E$ of the actual order, globally or recounted on the program. Alternatively retain a score list chosen through the reserve, including access to the entire actual program, **before** the spare count and filling. On all scores let $E$ count retained falls through the score. Debit the two omitted pivot probabilities, with sum $`\mu`$ averaged including zero on collisions. The full rank has $`\mu=0`$.
* Draw a uniform spare count from zero through $`b-1-p`$ and uniformly fill that many unused unreserved positions. At this stage fix a fresh correction $B$ and one real offset $c$. Allow full access to the program and setup here. Then draw the pair. The start $`X^-`$ has $y$ with enable low. Raising that enable gives the yes pivot. Replacing $y$ by $z$ gives the no pivot and end $`X^+`$. Both endpoints have label zero.

Use the sum $`e_2`$ of the two failures of
```math
U(X^-)\le E(X^-)+B(X^-)+c+1/8,\qquad
U(X^+)\ge E(X^+)+B(X^+)+c-1/8.
```
The loss in (1) is $`\mathcal L=\mu+\mathbb E e_2`$. Require each upper cut of $B$ to be a positive circuit of size at most $s$ **even just on the two endpoint supports together** for that setup. Correctness elsewhere and a common whole-array dominating sum are unnecessary. A signed sum with polynomial nonnegative integer coefficients can be counted in unary, paying all positive gates plus at most $`L(L-1)`$ gates for insertion on $L$ predicate occurrences when forming a cut. The estimate uses this total cut price. The upper construction uses one Boolean predicate times a nonnegative integer, so each nonconstant cut is the same wire.

In all constructions use the actual full or placed rank and $`A=E+F_\Sigma`$, with $`F_\Sigma`$ the true bit on the program. These are fixed before the pair draw. The pivot classifier is exact. By [the rank comparison construction](https://github.com/amcnamara/research-complexity/blob/02d14552902c09075c57d8235b0511002d6b5868/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign/mass.md#one-source-and-many-possible-tests) a cut of either counter has positive size at most the new signed circuit size. Even separate copies for all cuts cost at most twice this price times the number $M$ of runs, plus polynomial counting if needed. The lower bound on $`\mathcal L`$ needs no classification promise on a trimmed list. Any extra charge for mistakes only increases the loss.

## The amount of decrease

If $B$ has span at most $R$ at a fixed setup, then
```math
\mathbb E[B(X^-)-B(X^+)\mid\text{setup}]\le R\Delta_s . \qquad (2)
```
For each cut, fix the enable low for both signs. The yes value stays unchanged and lowering the no enable cannot increase its positive output. This gives a single test on the ballot at price $s$. Sum over the interval between the extreme values of $B$, weighting each cut by the length for which it is used. This works also for real coefficients. Equality is attained with $`B=RT`$ on the current data, ignoring the enable, for a maximizing $T$.

For the actual endpoint requirements take $`U=0`$, $`V`$ constant, $`B=(M-1)T`$ and $`c=1-M`$. The first test passes when $`T(y)=1`$ and the second when $`T(z)=0`$. This proves the upper bound of (1). If $U$ is already fixed for another purpose, take $`B=(W+M)T`$ with the same offset to buy the same guarantee. One may round $W$ up to an integer. Arbitrarily rescaling $B$ can pay a large *mean* rise in (2). This does not give the two one-sided successes.

## A single cut read directly from successful endpoints

Fix the choices before the pair draw. Let $`a_0`$ bound the start ranks above, and $`a_1`$ bound the end ranks below over both marginal supports. Let $`u_-,u_+`$ bound $U$ below and above there. If
```math
a_1-a_0\gt u_+-u_-+1/4, \qquad (3)
```
take the $B$ cut at $`u_--a_0-c-1/8`$. Every successful start passes it. Every successful end is strictly below it. Fix the enable low in its positive circuit as in (2). This gives a ballot test accepting all successful yes words and rejecting all successful no words. In particular the conditional expected $`e_2`$ is at least $`1-\Delta_s`$. This compares **all cross combinations** of the marginal words. The cut and pins have no dependence on the eventual pair.

## A short window inside the filled order

Write
```math
L=\lceil\log_2 p\rceil,\quad G=\lfloor P/H\rfloor,\quad
D=\lfloor G/L\rfloor,\quad C=2m+1,\quad h=\lfloor D/L^2\rfloor,\quad
a=\lfloor h/L^2\rfloor .
```
Here $`a=p^{3-o(1)}`$ is an oscillation allowance, not the number of cells in a block. The common scaled spare count $j$ ranges over $`0,\ldots,G-1`$ with probabilities between $`\alpha=\lfloor (b-p)/G\rfloor/(b-p)`$ and $`\beta=\lceil (b-p)/G\rceil/(b-p)`$. Both are asymptotic to $`1/G`$, since $`G=o(b-p)`$.

By [the actual addresses (29)](https://github.com/amcnamara/research-complexity/blob/02d14552902c09075c57d8235b0511002d6b5868/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign/filled.md#paired-occupancy-and-deletion), after subtracting a common offset the start is at most $`j+C`$, the end at least $`D+j`$. At every address $`D+C+k`$ for $`0\le k\lt G-C`$, each pivot sign has mass at least $`\alpha`$ over fills and pairs. When $`j\ge h+C`$, take just
```math
j-C-h\le k\lt j-C . \qquad (4)
```
For large lengths $`h+2C+1\le D`$, so all these addresses are strictly interior for **every** pair. If $`m_j`$ of them lack one or both signs on the retained list, the rest force at least $`h-1-m_j`$ falls between the endpoints. Each missing address costs at least $`\alpha`$ in omitted probability and occurs in (4) for at most $h$ values of $j$. Thus $`\mathbb E m_j\le h(\beta/\alpha)\mu`$, taking zero outside the test. The exceptional small $j$ probability is at most $`(h+C)\beta=O(L^{-3})`$. Using the shorter window is important for resolving savings on the scale $`1/L`$.

Let $u$ denote the probability of collision or of oscillation greater than $a$ over the possible endpoints at a fixed setup. One may bound oscillation on any larger set. Off these events and with $`j\ge h+C`$, (3) can fail only when $`m_j\ge h-a-2`$. Put
```math
\rho=1-\Delta_s,\qquad F=\frac{\beta}{\alpha}\frac{h}{h-a-2}=1+o(1).
```
Charging the missing mass by Markov gives
```math
\begin{aligned}
\mathcal L&\ge\rho(1-u-(h+C)\beta)+(1-\rho F)\mu,\\[0pt]
\mathcal L&\ge\frac{\rho(1-u-(h+C)\beta)}{\max(1,\rho F)} .
\end{aligned} \qquad (5)
```
The second inequality uses $`\mu\le\mathcal L`$. In particular at fixed positive advantage $`\Delta_s`$ trimming cannot improve the displayed bound eventually, even at the finer scale.

## Controlling oscillation without a gap assumption

Denote by $`\mathsf P`$ the joint law of $J$ and the measured injection. Under $`\mathsf Q`$ resample the latter independently from the uniform good injections. The [prefix identity](https://github.com/amcnamara/research-complexity/blob/02d14552902c09075c57d8235b0511002d6b5868/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign/information.md#the-information-cost) gives divergence in bits $`I(\Sigma;V)/H`$. Appending the reserve and fills does not change it.

For the coarse bound free all $p$ role positions. More generally suppose all possible endpoints agree outside a set of $f$ roles including the enable. Keep fixed roles at their agreed values. Bound the oscillation by the increase of $U$ from those $f$ slots low to high. Under $`\mathsf Q`$ collision costs at most $`2p/b`$. For the other term first use unrestricted uniform injections avoiding the reserve. At spare count $t$ the two arrays in this comparison have uniform current high sets of sizes $`t+c_*`$ and $`t+c_*+f`$ among the unreserved positions, where $`c_*`$ is the fixed high count among the roles. The uniform mean is increasing and each rise is counted at most $f$ times over $t$. Averaged over cells, the full change from empty to all unreserved positions high is at most $`W/H`$, because the conditional reserve completes the actual prefix in distribution. See [the resampling sweep](https://github.com/amcnamara/research-complexity/blob/02d14552902c09075c57d8235b0511002d6b5868/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign/information.md#comparison-after-independent-resampling). Conditioning on good injections costs at most a factor of two. Thus
```math
q_*=\frac{2p}b+\frac{2fW}{aH(b-p)},\qquad
u\le\frac{I(\Sigma;V)/H+1}{\log_2(1/q_*)}\quad(q_*\lt1) . \qquad (6)
```
Use Markov at $a$ then group by the exceptional event in binary relative entropy. No circuit for locating the extreme words is charged or needed. The proof even allows a computationally unrestricted increasing predictor.

For $`f=p`$ we have $`q_*\le p^{-2+o(1)}`$. Equations (5)–(6) prove (1) uniformly over laws at $`I=o(H\log p)`$. If the law first samples a common embedding or permutation independently of all setup choices and then draws the words, one may instead apply the cut argument **conditional on that embedding**. A uniform upper bound on each conditional advantage suffices. The correction in the upper construction still has to work without knowing that future choice.

## Checks

[Correction.lean](Correction.lean) proves the common cut test, the converse payment, the window and residual inequalities and the deletion debit after clearing denominators. Lean 4.19.0 at trust zero uses only subsets of `propext`, `Classical.choice` and `Quot.sound`. [correction.py](correction.py) checked 287,500 threshold cases, including 3,452 equalities, 430,016 window incidences, 31,008 residual gaps and 24,528 sweep comparisons. The general circuit and probability arguments are by hand.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-correction
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Correction.lean")
python3 -B "$dir/correction.py"
node graph/github_math.cjs "$dir/correction.md"
```
