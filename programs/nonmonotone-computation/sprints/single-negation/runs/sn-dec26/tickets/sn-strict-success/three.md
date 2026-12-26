# Success on three blocks and success on one

**RANDOM · candidate.** Consider the OR of three nonconstant increasing bits on disjoint blocks. Each has a small exact circuit with at most one NOT. A law with one NOT per draw beats two thirds on the OR precisely when a positive law beats one half on **some one** of the three bits, up to absolute factors in the two improvements and linear gate overhead. This comparison also works for exponentially small improvements, unequal block functions, arbitrary probability masses and either price convention. The exact conversion at inverse polynomial improvement is a further step.

## Prices and guarantees

Let $`F=h_1\lor h_2\lor h_3`$. Write $`s_i=S_1(h_i)`$ and $`B=2\sum_i(s_i+1)+80`$. Circuits are nonuniform DAGs with paid binary AND, OR and unary NOT, including input negations and every producer. Inputs, constants, wires and fan-out are free. There is one output and no depth bound. A law chooses a whole circuit independently of the input. Success is a lower bound on correctness at every input. The NOT cap applies on every draw. Only the target is required to be increasing. A positive law has no NOT on any draw. Let $u$ denote either the maximum or the mean gate count and $t$ the number of distinct draws. For size questions one may pool each Boolean table at its cheapest allowed realization, so finite support suffices even with mean cost.

| Given | Obtain | Price in the same convention | Support at most |
|---|---|---|---|
| One NOT on $F$, success $`2/3+\epsilon`$ | Positive on one $`h_i`$, success $`1/2+\epsilon/4`$ | $u$ for maximum, $`u/2`$ for mean | $`2t+2`$ |
| Positive on one $`h_i`$, success $`1/2+\delta`$ | One NOT on $F$, success $`2/3+2\delta/(27+24\delta)`$ | $`B+u`$ | $`3t+4`$ |

Both are lower bounds on success. The second excess is at least $`2\delta/39`$. The first direction needs no source circuits. In the second, $`0\le\delta\le1/2`$. There is no restriction on the new guards or on how the new law correlates answers at different inputs.

## Two cuts per draw

Write the guard as $g$ and the output as $`y=H(x,\neg g)`$, with positive $g,H$. For a positive circuit take $`g=0`$ and ignore the second argument. There are two positive bits

```math
L=g\lor H(x,1)=g\lor y,\qquad
D=g\land H(x,0)=g\land y,\qquad L+D=g+y. \qquad (1)
```

Either alone costs at most the size of the draw, replacing one NOT by one binary gate and sharing the guard. For a dummy guard use $y$ and zero. Both with the guard cost at most twice the size plus two.

Apply (1) to the three **exact** sources. Put $`A=\sum_i g_i`$ and $`W=\sum_i(L_i+D_i)=A+\sum_i h_i`$. The even and odd cuts of $`2A+F`$ at $2j$ and $`2j+1`$ are

```math
[A\ge j],\qquad [A\ge j]\land[W\ge j+1].
```

For $`A=j`$ the latter tests whether any block wins. For $`A\gt j`$ it always accepts. Write $`p=[A\ge2]`$ and $`r=(\neg p\land[A\ge1])\lor(p\land[A\ge3])`$. The bits $`p,r`$ encode $A$. Use their two complements to mask the four odd cuts and OR the selected answers. Thus $`S_2(F)\le B`$. A prefix table updating all thresholds on $k$ bits uses at most $`k(k+1)`$ binary gates, one AND and one OR per new entry. Here the two tables use at most $`12+42`$ gates. Four odd cuts, the two complements, three gates for $r$, eight for masking and three final ORs fit in the remaining 26.

For **two** blocks use the same cuts with $`0\le A\le2`$. On score positions zero through five leave the endpoints at zero and one. Keep one of the two pairs $`(1,2),(3,4)`$ uniformly, labeling it $`(1,0)`$. Label both entries in the other pair by one fair bit. Each position is correct with probability at least $`3/4`$. Each of the four rows has one fall, hence is $`C_t\lor(C_l\land\neg C_j)`$ for its rise, fall and final rise at $`l,j,t`$, where $`C_i`$ is the cut at $i$. This also fits in $B$. This is the scalar pairing in the [05:35:58 comparison](https://github.com/amcnamara/research-complexity/blob/39a749fa557adc6a4dbce8d6ce664a6619f52f52/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-053558-budgets.md).

## Extracting one positive law

Now use **any** receiver on $F$. Let $U$ be its mean guard and $Y$ its probability of output one. Only $U$ and $`U+Y`$ have guaranteed positive representations as sums. Start at all zeros. At each step vary one fresh block, keeping all earlier blocks at losing words and all later ones at zero. Write $l$ for $U$ at the start of the step. If some losing setting of this block increases $U$ by **more** than $`1/3`$, fix it and proceed. Three such increases are impossible since $`0\le U\le1`$. On one fixed restriction with fresh block $i$ we therefore have, with $`T=l+2/3`$,

```math
\begin{array}{ll}
h_i=1 & U+Y\ge l+2/3+\epsilon=T+\epsilon,\\[0pt]
h_i=0 & U+Y\le l+1/3+1/3-\epsilon=T-\epsilon .
\end{array}\qquad (2)
```

The first line uses monotonicity of every guard from the fresh block's bottom. The second uses a bound on **every** loser of that block. The restriction and $T$ are fixed before seeing the input. This is the mean-guard argument in the [stopping review](https://github.com/amcnamara/research-complexity/blob/2f90744cff7ffeb096ca9557e533aaa64c9429f3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-dyadic/review.md#independent-stress-test-for-the-stopping-claim) at a strict success level.

Give each of the two restricted cuts (1) one quarter of its original draw's probability. Give constant one mass $`(2-T)/4`$ and zero mass $`T/4`$. These are legal since $`0\le T\le2`$. The output probability is $`1/2+(U+Y-T)/4`$. This proves the first row of the comparison without sampling, with both prices as stated.

## A positive advantage in just one block suffices

Relabel that block first. Draw a positive bit $P$ on that block with success at least $`1/2+\delta`$. Use (1) on all three exact sources. We will count $P$ twice when it is one, and give no weight to the first block when it is zero. For $`b=(b_1,b_2,b_3)`$ define

```math
a(b)=2(P\land b_1)+b_2+b_3,\qquad
V=\begin{cases}3&g_1=g_2=g_3=1,\\[0pt] a(g)&\text{otherwise},\end{cases}
\qquad W'=1+a(L),\qquad Q=\bigvee_i D_i .
```

For $`j=1,2,3`$ the cut $`[V\ge j]`$ is $`[a(g)\ge j]\lor\bigwedge_i g_i`$, since $`a(g)\le3`$ off the all-high case. Thus the following circuit, with $j$ uniform independently of $P$, uses only one NOT.

```math
Q\lor[W'\ge j+3]\lor\bigl([W'\ge j]\land\neg[V\ge j]\bigr). \qquad (3)
```

The two four-bit tables cost at most 40 gates. Two products with $P$, the all-high override, the OR for $Q$ and the final gates fit in the other 40. Compute $P$ once. The total per draw is bounded by $B$ plus its actual size.

Here is the count of accepting rows conditional on $P$. A high-guard winner sets $Q$ and all three accept. Otherwise $`Q=0`$, and the number is $`\min(3,W'-V)`$. Indeed $`0\le V\le3`$, $`W'\ge V`$, and the rows test whether their residue occurs among the integers strictly after $V$ through $`W'`$.

* At a loss, $L=g$. With any guard low the count is one. With all high it is $2P$. Its expectation is at most one in either case.
* If the first block wins the count is at least $`1+2P`$. If either other block wins the count is at least two. In the case $`Q=0`$ each winner has low guard and adds its own weight to $`W'-V`$ beyond the initial one. This includes simultaneous winners.

Consequently (3) is correct with probability at least $`2/3`$ everywhere and at least $`2/3+2\delta/3`$ when the first block wins. The all-high override matters. Omitting it and using just the three cuts of $`a(g)`$ at an all-high loss gives one accepting row at $`P=0`$ and two at $`P=1`$. With $`\Pr(P=1)=1/3`$ the false positive probability would be $`4/9`$.

Finally, with probability $`\alpha=8\delta/(9+8\delta)`$ replace (3) by the four-row law on the **other two** blocks. When the first block is the sole winner, pessimistically charge zero successes to that branch. On every other input the branch has success at least $`3/4`$. The two guarantees coincide,

```math
(1-\alpha)(2/3+2\delta/3)
=(1-\alpha)2/3+\alpha\,3/4
=2/3+\frac{2\delta}{27+24\delta}.
```

This proves the second row, including the support bound. The external chooser uses no observations of the input. Only the circuit gates evaluate $P$.

## Checks

Run from this directory with Python 3.10+ and Lean 4.19.0.

```sh
python3 -B controls.py
~/.elan/bin/lean +leanprover/lean4:v4.19.0 -t0 -DwarningAsError=true Three.lean
```

* [Three.lean](Three.lean) checks the choice of block, the two inequalities and constant masses for weights with a common denominator, (1), the three vote bounds for all Boolean patterns, the mixture arithmetic after clearing denominators and the width-two odd cut for the same-bit comparison. The printed dependencies are contained in `propext`, `Classical.choice` and `Quot.sound`. The vote bounds and (1) have empty axiom lists.
* [controls.py](controls.py) builds the binary DAGs. Above the supplied guard and two frozen outputs per block the replay used 80 gates including two NOTs for the exact OR, 36 including one NOT for each pair row, and 57 including one NOT for (3) with $P$ supplied. It passed 512 exact cases, 1,024 conditional vote counts and 3,072 exact rational mixture checks. On three two-bit ANDs it ran all six block orders at each of three improvements including $`1/(2^{80}+1)`$.
* The interpretation for arbitrary real laws, costs for general circuits and asymptotic conclusions are hand arguments. These checks give no independent verdict or priority claim.
