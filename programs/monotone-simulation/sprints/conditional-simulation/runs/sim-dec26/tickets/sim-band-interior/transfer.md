# A positive band from a sum of separately recounted ranks

Use [the fixed opposed cylinder, counts and positive tests (1)–(3)](order.md). The entire input circuit is exact, with one fixed order of the NOTs. No size assumption on a deterministic circuit for a smaller target is needed **if the placements below are given**.

## Finite implication

Take a Boolean function $g$ of $m$ inputs with the following placement for $j$ copies in the native graph. For each $`i=0,\ldots,j-1`$ fill a labelled graph by constants and one edge per input bit in each of the $j$ words $`x_0,\ldots,x_{j-1}`$. Its answer is the OR of $`g(x_a)`$ through $`a=i`$, its weight is $`C+\sum_a |x_a|+i`$, and each successive stage at fixed data adds just one edge. Each placement is a positive projection and uses all the data even at disabled positions. For example [the earlier two-index construction](https://github.com/amcnamara/research-complexity/blob/ee229cfda766d6b5f10630000506730fa223fc6d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/windows.md#a-graph-for-many-ballots-with-one-edge-per-data-bit) suffices for increasing $g$ of ordinary size $t$ whenever
```math
4t+2(m+1)+2+2\sqrt{j(m+1)}\le v/2. \qquad (6)
```

Suppose $`1\le\ell\le m+1`$ and
```math
\Gamma=jh-R-(j\ell-1)\Delta\gt0 . \qquad (7)
```
Then there is a positive answer on **any** $`\ell`$ consecutive weights of $g$. Put
```math
\gamma=\frac{\Gamma}{j(h+R)},\qquad
T=\left\lceil\frac{8(m+1)}{\gamma^2}\right\rceil .
```
A price is $`Ts+T(T-1)`$ at original signed size $s$, or $`O(Ts+T\log^2(T+2))`$ by sorting. The placement pins used by a chosen test cost no gates. At polynomial $s$ the price has one polynomial degree whenever (7) holds. Indeed $`j,m`$ are bounded by the graph dimension for disjoint variable edges, and (7) implies $`R\lt jh`$. Even a single unit of surplus suffices. An empty label class on the desired interval allows a constant.

In particular if $`k_w\le k`$ and $`j=k`$, it suffices that $`(k\ell-1)(M-1)\lt h`$. With more copies this improves. At $`j\gt k-1`$ one can take any fitting width with
```math
\ell\Delta\le h\left(1-\frac{k-1}{j}\right)
\quad\text{when }\Delta\gt0 . \qquad (8)
```
If $`\Delta=0`$, $`jh\gt R`$ permits even the whole cube. All formulas allow replacing $`k-1`$ by the average $`R/h`$.

## The price of restoring comparability

Fix a requested band $`[l,l+\ell-1]`$ and any tuple of $j$ ordered pairs $`(y_i,n_i)`$ of yes and no words in that band. For stage $i$, fill earlier positions with their no words, later positions with their yes words, and the current position with either word of pair $i$. Write $`Y_i,N_i`$ for the resulting graphs. Their labels are one and zero respectively. The graphs $`N_i,Y_{i+1}`$ have **identical data** with an additional enable edge in the second.

The reference sums $P$ of (2) need not satisfy $`P(N_i)\le P(Y_{i+1})`$. Their ignored counts in a common layer differ by one, in the wrong direction. But
```math
P(N_i)\le P(Y_{i+1})+\Delta . \qquad (9)
```
To see this, at weight $w$ delete one ignored one from the reference input of $`N_i`$. Now its prefix is identical to that of $`Y_{i+1}`$, and the two inputs are comparable in order. All the even tests for $w$ are positive there, also off their counted layer. The sum of possible decreases, over the distinct reference weights, is at most $`D_0`$ by (3) at unit shift. Alternatively extend the prefix on $`Y_{i+1}`$ to the one on $`N_i`$, paying at most $`D_1`$. The middle-third reserve permits both moves.

At each stage and layer the actual test must work on a **free** current word. Fix the other positions as above. Use the constant ignored count
```math
w-c-C-i-\sum_{a\ne i}|x_a|-p,
\qquad p=\begin{cases}
l& D_0\le D_1,\\[0pt]
l+\ell-1& D_1\lt D_0 .
\end{cases} \qquad (10)
```
This lies within the available range by putting a word of weight $p$ in the free position. The count is independent of both members of the free pair. These are **different** fillings for different stages and choices of the other words. They need not preserve the order between stages. We already paid (9) on the references.

Let $`U_i,V_i`$ be the sums of the actual **odd** tests from all the layers on the two current words. When (10) uses $`p=l`$, every actual ignored count is at least its reference. Monotonicity and (2) give $`U_i\ge P(Y_i)+h`$. For the no graph the common upward shift across layers is at most $`\ell-1`$, so by (3) we have $`V_i\le P(N_i)+(\ell-1)\Delta`$. For the other choice the no comparison improves to $`V_i\le P(N_i)`$ and the yes comparison loses at most $`(\ell-1)\Delta`$. Thus
```math
\begin{aligned}
\sum_i (U_i-V_i)
&\ge j(h-(\ell-1)\Delta)+P(Y_0)-P(N_{j-1})
+\sum_{i=0}^{j-2}(P(Y_{i+1})-P(N_i))\\[0pt]
&\ge j(h-(\ell-1)\Delta)-R-(j-1)\Delta=\Gamma .
\end{aligned}\qquad (11)
```
The end loss is the **sum of local drop counts**. The shift losses depend on the variation of the **same global rank**. No common positive boundary for an individual run and no uniform bound on the runs of the union was used.

## One circuit independent of the input

Draw the $j$ pairs independently from any law on ordered yes/no pairs in the band. Average (11). Among the at most $`j(h+R)`$ stage, layer and odd test choices, there is one with expected yes-minus-no gap at least $`\gamma`$. Fix the other pairs by averaging. Independence preserves the law at the current position and (10) uses no information about that position. This gives one positive test of size at most $s$ with the indicated expected gap.

For clarity, use [the exact rounding in the local-window proof](https://github.com/amcnamara/research-complexity/blob/ee229cfda766d6b5f10630000506730fa223fc6d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/windows.md#a-single-fixed-padding-and-exact-extraction). Start with unit weight on every ordered pair. For the normalized weights choose such a test and multiply each weight by $`(1-\theta)^b`$, with $`\theta=\gamma/2`$ and $`b\in\{-1,0,1\}`$ its gap on that pair. Since the expected gap is positive, the negative probability is at most one half. The total weight ratio is at most
```math
1-\theta\gamma+\theta^2/(2(1-\theta))\le 1-\gamma^2/4 .
```
After $T$ choices the total falls below one, starting from at most $`2^{2m}`$. All pair sums are now strictly positive. Threshold the resulting vote count at its minimum on yes words. This threshold is fixed advice. Inserting bits one by one into unary threshold counts costs $`T(T-1)`$ gates. The sum over all layers in (11) was used to choose individual positive tests. The final circuit has no free law, no distributional error and no input-dependent pin selection.

## Checks and comparison

The approach uses the ordered pairs of [Sheshadri v2, Theorem 17](https://arxiv.org/pdf/2608.07611v2#page=30), and [Fathi v1, Lemma 12, Theorem 13 and the separation argument](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=12). The previous [local width estimate](https://github.com/amcnamara/research-complexity/blob/ee229cfda766d6b5f10630000506730fa223fc6d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/windows.md) charges $j$ copies against one common list on the union and keeps one common filler. Here (9) and (10) separate the comparison from the actual tests and account for an a priori different list on every weight.

[Transfer.lean](Transfer.lean) proves the two one-sided estimates imply the needed stage bound, the transition arithmetic, the full list telescope and the loss identity. Lean 4.19.0 with trust zero reports only `propext` and `Quot.sound`. [transfer.py](transfer.py) imports [the score routine](order.py) and checks a finite two-copy Boolean example, both shifts and changing rank functions. It found 4,032 reversals of the uncorrected comparison, 46,848 valid bounds, 30,912 strictly positive guarantees, 256 equalities and four zero gaps. These are checks of inequalities. The circuit interpretation, fixing and rounding are hand proofs.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Transfer.lean")
python3 -B "$dir/transfer.py"
node graph/github_math.cjs "$dir/transfer.md"
```
