# Arbitrarily large switch losses paid in the same box

**COVER · structural obstruction.** Given **any** identity $`C_n+Q=R`$ with positive budget $b$, we construct another full identity at cost $3b+2q$, where $q$ is the number of coordinates other than the outside singles and outside pairs. This works for one fixed split, simultaneously for **all** price rows. On separated outside assignments the losses can be arbitrarily large while every change of column at fixed outside sum uses the very same $2q$ additional factor slots. This is conditional on the supplied pair. It gives no cheap starting pair.

## 1. Why the earlier controls matter

[Outside words, Section 4](../../reports/2026-12-30-112327-outside-words.md) at `e7a2d40a01d6135bdf73a3013000ccd4b8fa2be4` already allows $`Q\mapsto Q+R`$, $`R\mapsto 2R`$ at unchanged positive cost. More generally use $`Q+\lambda R`$ and $`(1+\lambda)R`$ for $`\lambda\gt0`$. At any primary $a$ and comparison $W$, the loss (2) of [Switches](switches.md) at `f6a0ce749c043070120a81389219388567d54af2` becomes

```math
(1+\lambda)\ell_Q(a,W)+\lambda\ell_{C_n}(a,W).
```

Indeed maximizing faces add, including their ties. So even a large loss can come directly from the target. If both budgets matter, a supplied negative lift of cost $`b_-`$ now costs at most $`b_-+b`$.

The inexpensive sign test in that report uses only unary outside signs to pass the crossing readings. For any nonempty proper subset of the outside labels put weight two on that subset and one elsewhere. Give internal pairs of the subset weight $`-1/(8s)`$ and all other outside pairs weight $-4s$. Any nonsingleton with an outsider has score at most $2s-4s$, an outsider singleton loses to a desired singleton and adding another desired bit within the subset improves the score. The unique target outside word is the subset, while all unary signs are positive. A free bit with price zero and one positive crossing to an outsider distinguishes its actual reading from the sign test's all-ones reading. Dropping these correlated assignments would therefore change the decision.

## 2. Two copies of the outside projection

Use $s$ outside labels. Split the coordinates as $`B,U`$ with $B$ all outside singles and pairs, $U$ all remaining coordinates including the free pairs, and $`q=D-s(s+1)/2\gt0`$. Put

```math
Y=\pi_B R=C_s+\pi_B Q.
```

Let $d$ be a linear functional on $B$. For definiteness encode all outside words as distinct consecutive binary integers using their singles. Use the group label, selectors and bank bits of [Switches, Section 2](switches.md) as the most significant bits, in that order. This uses one fixed functional before the array is chosen. Every cylinder then occupies a separate interval with integer endpoints, with gaps of at least one between intervals. For a primary $a$ on $B$, write $`I_a=d(F_{C_s}(a))`$. The construction below also works with arbitrary linear $d$ and the stated interval separations.

Choose $`C\ge\max_{y\in Y}|d(y)|`$ and $`M\gt\mathrm{diam}_\infty(\pi_U R)`$ positive, as large as desired. Define

```math
L(t^+,t^-)=M(2C+d(t^+)-d(t^-)),\qquad t^+,t^-\in Y,
```

```math
H=\{(t^++t^-,u):t^\pm\in Y,\ \|u\|_\infty\le L(t^+,t^-)\}.
```

The radius is nonnegative. This polytope costs at most $2b+2q$ using two independent projected lifts and two inequalities per other coordinate, including when the radius vanishes. Use

```math
Q'=Q+H,\qquad R'=R+H=C_n+Q'. \qquad (1)
```

The new positive budget is at most $3b+2q$, the new negative budget at most $`b_-+2b+2q`$ if one was supplied. This is constant overhead in the positive budget since $`b\ge D`$ by ordinary slack rank (differences of target words span all coordinates). No change to a target price or output is needed. We claim a real size bound. The scales may depend on the supplied polytopes.

At primary $a$ both $`t^\pm`$ range independently over $`Y_a=F_Y(a)`$, with the entire allowed box retained. Thus on projection to $U$ the addition contributes a cube of radius $`M(2C+\mathrm{width}_{Y_a} d)`$. At a generic outside primary $`Y_a`$ is a point and this is the **same** cube everywhere. There is no assumption that $`Y_a`$ is a point at the tested prices.

## 3. Loss for every reset, including ties

Take $`W=(w,z)`$ arbitrary on $`B,U`$ and $`\tau=M\|z\|_1`$. The two box endpoints at each coordinate give

```math
h_H(W)=2C\tau+h_Y(w+\tau d)+h_Y(w-\tau d).
```

The support of $`F_H(a)`$ is given by the same formula with $`Y_a`$. Consequently

```math
\ell_{Q'}(a,W)=\ell_Q(a,W)+ \ell_Y(a,w+\tau d)+\ell_Y(a,w-\tau d). \qquad (2)
```

Each of the last two losses includes the corresponding $`C_s`$ loss plus a nonnegative loss from $`\pi_B Q`$. If $`\max I_a\lt\min I_{a'}`$, then

```math
\ell_{Q'}(a,W)+\ell_{Q'}(a',W) \ \ge\ 2\tau(\min I_{a'}-\max I_a). \qquad (3)
```

Indeed retain the plus loss at $a$ and the minus loss at $`a'`$ on $`C_s`$. Lower bound the first global support by the support on $`F_{C_s}(a')`$ and the second by that on $`F_{C_s}(a)`$. On the former face changing $`w-\tau d`$ to $`w+\tau d`$ improves the support by at least $`2\tau\min I_{a'}`$ and on the latter by at most $`2\tau\max I_a`$.

For a list of $h$ intervals with successive gaps at least one, at most one loss is strictly below $`\tau`$. Pairing the two extremes and continuing inward gives total loss at least $`\tau\lfloor h^2/2\rfloor`$. This works even when the chosen primaries, their tied completions and the reset depend on the new representation. In every array from (3) of the switch test, $`\|z_A\|_1\ge1`$. Thus **all** arrays allow at most one small loss per reset after this addition, with an arbitrarily high absolute threshold. For $z=0$ the bound is zero, as it must be at $W=0$.

## 4. One preimage per distinct sum

A large loss alone does not say which factors must vary. The following assignment shows that even the **actual changes** can use one fixed set of slots.

Call a sum $S=p+v$ separated if it has a decomposition with $p$ a target word, $`v\in F_{Q'}(a)`$ for some outside primary, and

```math
\mathrm{dist}(d(p_B),I_a)\ge1. \qquad (4)
```

Here subscripts denote coordinate projections. For a strict outside word any different target outside word passes (4). In the cylinder experiment fix any one comparison winner $`p_*`$, even in a tie. Every column $`p_*+v`$ from each of the old negative faces passes in all but at most one cell. No restriction on the other primary or comparison ties is needed.

**Choose the outside data first.** For every occurring total outside value $`S_B`$, choose once a triple $`r,t^+,t^-\in Y`$ with sum $`S_B`$ maximizing $`L(t^+,t^-)`$. Such triples exist by (1) and compactness. For this triple fix one extension $`r^0\in R`$ of $r$ and one preimage in each of the three supplied lifts. All these choices are functions of $`S_B`$ alone. They can be completely nonuniform.

For **every** separated sum with this outside value,

```math
\|S_U-r^0_U\|_\infty\le L(t^+,t^-). \qquad (5)
```

To see this, take any witnessing decomposition from (4). Write $`v=v_0+(y^++y^-,u_0)`$ with $`v_0\in Q`$, $`y^\pm\in Y_a`$, $`\|u_0\|_\infty\le L(y^+,y^-)`$. Every maximizing decomposition has these properties by additivity. In turn write $`y^\pm=x^\pm+v^\pm_B`$ with $`x^\pm\in F_{C_s}(a)`$ and $`v^\pm_B\in\pi_B Q`$. Fractional maximizers work as well. One feasible triple at $`S_B`$ is

```math
p_B+(v_0)_B,\quad y^+,\quad y^-.
```

If $`d(p_B)`$ is above the interval, exchange $`p_B`$ with $`x^+`$ in this triple. Both changed entries still belong to $Y$ and the radius increases by at least $M$. Below the interval exchange with $`x^-`$ instead, with the same gain. Hence the **chosen** maximum radius exceeds the old one by at least $M$. Both $`p+v_0`$ and $`r^0`$ are in $R$, so the difference of their $U$ coordinates costs less than $M$ in maximum norm. Adding $`u_0`$ proves (5).

Now choose the fixed three preimages and use $`u=S_U-r^0_U`$ in the box whenever (5) holds. Otherwise choose one arbitrary preimage of that distinct sum. This is a rule on the sum alone, even if it has mutually inconsistent witnesses, or another decomposition for which (4) fails. No price query gets to reassign the column.

## 5. Which payments actually change?

Use row multipliers from the support calculation. In the three old lifts take optimal multipliers for $W$, $`w+\tau d`$, $`w-\tau d`$ respectively, with the latter two read on the projected outputs. On the upper and lower inequalities of the box take $`[z_i]_+`$ and $`[-z_i]_+`$. This identity follows by expanding the slacks. The box contributes $`L\|z\|_1-z\cdot u`$ and the two shifted terms cancel its variable radius. The remaining constant is $`2C\tau`$, exactly as in Section 3. This gives one common nonnegative table for all prices and sums.

For any pair of separated sums with the **same total outside value**, the three sets of old lift slacks are identical. If the change on $U$ is $`\delta`$, the signed changes on the box inequalities are exactly $`(-\delta,\delta)`$. The absolute payment change at any $W$ is therefore

```math
\sum_{i\in U}|z_i|\,|\delta_i|. \qquad (6)
```

For a signed mixture of any such differences, even from different outside values, use the **total** $`\delta`$ in (6). The map is linear before taking absolute values. In particular every within-face change in (6)–(8) of [Switches](switches.md) outside the one possible cell is of this form, because its outside difference is zero. The large rank and quantitative payment lower bounds can be accommodated in the very same $2q$ inequalities over all these tests. This does not say that the total payments lie in the box alone. The common part of a pair of columns can pay in the three old lifts.

## 6. Even between different outside totals

There is a second common factorization which separates the price of the outside projection from the rest of the problem. Let $`b_Y`$ be **any supplied lift budget for $Y$**, for example $b$ by projection. The outside projection of $`R'`$ is $3Y$, so a lift of $Y$ is already necessary in the full system. Choose $`E\ge\max_{r\in R}\|r_U\|_\infty`$ and take $`M\gt2E`$ in the same construction.

**Claim.** On every separated sum against **all** rows the width needed is at most $`3b_Y+2q+1`$. This bound holds inside one common table on **all** sums of width at most $`b+3b_Y+2q+1`$. In the full table the $b$ original slots for $R$ vanish on every separated column. The claim is about numerical factors. It charges no cost for evaluating a row coefficient.

Use the maximizing triple of Section 4. For separated sums the swap gives the stronger fit

```math
\|S_U\|_\infty\le L(y^+,y^-)+E \le L(t^+,t^-)-E. \qquad (7)
```

Take three copies of the outside lift on $`r,t^+,t^-`$, with row multipliers at $`w,w+\tau d,w-\tau d`$. Use box slacks with radius $`L(t^+,t^-)-E`$ on the vector $`S_U`$ itself. The last column coordinate is one with row coefficient

```math
h_R(w,z)-h_Y(w)+E\|z\|_1\ge0. \qquad (8)
```

For the sign, extend any optimizer of $w$ on $Y$ to a point in $R$. Expanding these payments before adding (8) gives

```math
h_Y(w)+h_Y(w+\tau d)+h_Y(w-\tau d)+2C\tau-E\|z\|_1 -w\cdot S_B-z\cdot S_U.
```

Adding (8) gives exactly $`h_{R'}(W)-W\cdot S`$. There is no dependence on a particular decomposition of a separated sum. In fact choose this rule whenever the rightmost fit in (7) holds.

For all other sums use the ordinary lift of Section 5, with the two projected blocks supplied at cost $`b_Y`$ each. Share their row factors and the box rows with the preceding construction. Set the new first outside block and the last scalar to zero in these ordinary columns. Conversely set the $R$ block to zero in the columns using (7). All columns have now been specified once across the full table, proving both width bounds. Equal outside totals in the separated part still give exactly (6).

Thus even across different outside totals the entire separated test can be represented at the cost of three outside copies and $`O(D)`$ further entries in a common table. In particular, giving a separate fresh budget to each pair of different outside assignments can substantially overcount. A genuine lower bound for $Y$ itself, new information from the unseparated columns or joint restrictions on other splits would change that assessment.

## 7. Boundary of the obstruction

The construction preserves the full cancellation identity for every reading, including arbitrary outside interactions and free pair products. It simultaneously defeats a universal retention premise and a proposed multiplication of the within-face payment ranks over different outside words at a fixed split. Even an unbounded family of distinct resets uses the same box. This is stronger than just making a preselected list of optimizers disagree.

Between distinct outside totals it leaves the projected problem itself. The matching outside cell and joint constraints from varying the split also remain open. It supplies no unconditional upper bound on $b$. Deleting this particular recorded addition returns the supplied positive cost $b$. Recognizing a similar geometric summand of an arbitrary cheap pair would not supply a lift of its residual. Any resulting bound on the residual cost must be proved separately.

## 8. Exact controls and formal scope

[absorption.py](absorption.py) uses a fixed four-bit instance with two outside bits, two free bits, $`Q=C_4`$, $`R=2C_4`$, $`Y=2C_2`$ and supplied simplex budgets $b=16$, $`b_Y=4`$. All $q=7$ other coordinates are present. Every nonempty outside tie set occurs because $`C_2`$ is a simplex. The triple maximizing the radius is obtained by assigning two of the six units of barycentric mass to each copy, putting the largest codes in the plus copy and the smallest in the minus copy. Uniqueness of total barycentric masses and the exchange of out-of-order units justify this even against fractional splits.

The replay uses $C=6$, $M=7$, $E=2$ and 74 rows, with nonzero outside pairs, tied resets, free pair prices, both crossing signs and an outside coefficient of 100,000. It compares support by direct enumeration of outside vertex pairs with the shifted formula. There are 1,110 loss tests and 1,258 ordered interval tests. Of 16,384 decompositions, 4,608 witness separation by the displayed outside choices. They give 7,856 distinct sums overall, including 3,520 with both types of witness. Classifying by the direct fit leaves 1,316 ordinary columns. The width-43 full table of Section 6 passes 581,344 slack equalities and 478,040 comparisons of box payments on equal outside totals. Columns are recorded at twice their value for exact integer arithmetic. This samples the boxes and tests one finite instance.

[Absorption.lean](Absorption.lean) checks the interval gap implication, scalar conservation and gain under exchange, the coordinate fit, sign of (8), all-row expansion and absolute payment on a box coordinate. Each of the seven declarations reports only `propext`, `Classical.choice`, `Quot.sound`. The geometric arguments, simultaneous choice and lift bookkeeping remain hand proofs.

```sh
t=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/outside-switches
python3 -B "$t/absorption.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$t/Absorption.lean")
```
