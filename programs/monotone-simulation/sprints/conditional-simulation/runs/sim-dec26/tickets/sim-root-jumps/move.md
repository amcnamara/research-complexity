# A large deletion must be shared by two hard classes

This is a necessary condition for the remaining escape in [the repeated construction](repeat.md). A supplier that sometimes deletes most of a true input need not have the property below. Both answers must undergo a large deletion at the **same step**, with a common unary input. Even the new data after changing the input to that common address must remain hard to separate.

## Conditional statement

Use the [fixed seed](envelope.md#one-step-on-the-seed), $`L=\log_2 n`$, $`\tau=\log_2\log_2 m`$, and $`r=\Theta(L)`$. Assume eventual ordinary K3 size $`n^A`$ and one polynomial positive single-child supplier as in [the repeated construction](repeat.md#two-consequences), valid on all local inputs, with $`s\lt r`$, $g=r-s$ and $`d=\lfloor r/g\rfloor+1`$. Its deletion and head may read the unary input. The hypothesis includes no circuit for the ideal child. Allow increments of at most two or arbitrary positive addresses.

Suppose **no** single polynomial degree eventually gives the seed a rank of width $`O(m/L)`$ with all score cuts positive at that price. Fix any constants $`K,\alpha,C,J\ge1`$ and put $`b=\lfloor\alpha L/\tau\rfloor`$. At arbitrarily large lengths there must be more than $`Km/\tau`$ distinct starts

```math
 Km/\tau\le p\le m-r
 \qquad (1)
```

with the following properties. For each such start there are two laws on original inputs, one on true words and one on false words within $`[p,p+r]`$. Use plus for true and minus for false. Follow the same [iteration (4)](repeat.md#the-common-construction) on each, starting with $`u_0=m-p`$. Write $`z_j,u_j`$ for its words and addresses, $`w_j=|z_j|`$. Every word keeps its original truth value throughout, and every sum stays in $`[m,m+r]`$. The terminal words have weight at most $k+s$.

There is a common step $`0\le i\lt d`$ such that the following hold.

* At the root, before step $i$ and at the end, weights and addresses are constant within each class. At these stages

```math
 b\lt w_j^--w_j^+,\qquad
 0\le u_j^--u_j^+,\qquad
 w_j^--w_j^++u_j^--u_j^+\le r .
 \qquad (2)
```

  At the end the upper bound is $s$.

* Put $`w=w_i^+`$, $`W=w_i^-`$. Both are at least $p/2$. Re-evaluate the supplier on $`z_i`$ at the **same constant** $`u=m-w`$ on both classes. Its retained words are true on the first class and false on the second. Write $`q,Q`$ for the resulting constant weights and $`a,c`$ for the resulting constant addresses. Then

```math
 b\lt Q-q,\qquad 0\le c-a,\qquad Q-q+c-a\le s .
 \qquad (3)
```

  On **both** classes the number of positions deleted and the increase of the output address over its input are each at least $`p/(4d)`$. These two lower bounds also hold on the false class at its own upper test $`v=m+r-W`$. Thus the phenomenon occurs even on the actual low and upper promises separately. Here the address increase measures $`a(z,u)-u`$. The separate increment bound compares the outputs at adjacent unary inputs.

* For every positive binary circuit $G$ of size at most $`n^C`$ on the joint list of original words, all trace words and addresses, and the pair returned by the new common query,

```math
 \Pr_+[G=1]-\Pr_-[G=1]\lt n^{-J}.
 \qquad (4)
```

  In particular this holds for a test of just the sparse terminal word, or just the new retained word. At every unpinned stage the expected negative weight exceeds the expected positive weight by at least $`b+1-O((m+r)n^{-J})`$, increasing the internal test price to include the short bands as in the proof.

These conclusions are necessary in combination. No existence of such laws for K3 is asserted. For example if a polynomial supplier has $`a(y,v)-v=O(m/(d\tau))`$ just on false inputs and their own upper tests, the desired seed width follows by taking $K$ large. The same holds for a bound of that order on the **number of positions erased** just on that side. This complements the earlier [low-only test for multiple children](repeat.md#many-children-and-a-single-low-subset).

## Many starts are needed

Call a start hard at exponent $E$ if no positive circuit of size $`n^E`$ agrees with $h$ on its span $r$ interval. For **any fixed** $E$, there must be arbitrarily large lengths with more than $`Km/\tau`$ hard starts in (1).

Otherwise cover weights below $`\lceil Km/\tau\rceil`$ by [the earlier short intervals](https://github.com/amcnamara/research-complexity/blob/647cfb257b1e233fb7c5604131acb93175eb324d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/bands.md#one-degree-on-the-fixed-seed) of $b+1$ weights. Among the $r+1$ residues of starts take one with at most $`Km/((r+1)\tau)`$ hard starts in (1). The aligned full blocks cover the remaining range except for at most $2r$ end weights. Use short intervals on these ends and inside each aligned hard block. This costs at most

```math
 O\left(1+\frac{Km/\tau+2r}{b+1}
       +\frac{m}{r+1}
       +\frac{Km}{(r+1)\tau}\left\lceil\frac{r+1}{b+1}\right\rceil\right)
 = O(m/L)
```

blocks. All other aligned blocks are affordable by definition. Shorten intervals by clipping where needed. As in [the rank construction](envelope.md#one-step-on-the-seed), block boundaries and clipped answers give all score cuts at one degree. This contradicts the assumed failure. We will choose $E$ after fixing the other prices.

## Restrict to inputs still needing the terminal

Fix a hard start $p$. In the [leaf (5)](repeat.md#the-common-construction) guard its second term also by $`[w_d+u_d\ge m+g]`$. This is valid since at any live true leaf that inequality holds. For an upper-bound argument we can first take any exact positive implementation of the sparse answer, regardless of size. Now replace the answer inside this guard by zero and by one to obtain small positive bounds $`G_0\le G_1`$. They sandwich the target in the root interval.

Restrict to words there on which $`G_0=0`$ and $`G_1=1`$. A positive separator $D$ on these words suffices by $`G_0\lor(G_1\land D)`$. Neither class may be empty at a hard start of sufficiently large exponent. Since this is a single chain, every head on such a trace must be the identity on its child bit and every exterior clip inactive. Thus the initial truth travels to the end. Indeed a true node requires the ideal one and there is no overflow at the next node, so its retained data are true. A false node keeps false data by deletion. The extra leaf guard gives $`m+g\le w_d+u_d\le m+r`$ and $`u_d\ge m-k+g`$.

On each remaining true input choose the first step $i$ satisfying

```math
 w_i\ge p/2,\qquad w_i-w_{i+1}\ge p/(2d).
 \qquad (5)
```

It exists since the weights are decreasing weakly from at least $p$ to at most $`k+s\lt p/2`$ eventually. Use the first crossing of half and sum the losses up to that crossing.

Split the true domain by $i$, by the two integer labels at stages $`0,i,d`$, and by the returned weight and address at the new query on $`z_i`$ at $`m-w_i`$. For each such class, split the false domain by the two labels at the **same** three stages and by the returned weight and address at that **same** query argument, now fixed by the true class. These are at most $`m^{O(1)}`$ classes per side since only constantly many labels are recorded. One need not recognize the classes positively.

The gluing rule is the two-domain case of [SYNTH's splitting argument (4)](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md#gluing-at-a-shared-position). If every pair has a separator on the joint list in (4), AND over the false classes for each true class, then OR over the true classes. Every true word passes its own term. Each false word is rejected in every term. The list uses only positive preprocessing with $d$ supplier copies and one extra copy at the chosen constant. We can pay for all copies for each pair.

## A single pair of laws and the order of the labels

Take an exponent $`C'\ge C`$ large enough also to afford counters, clipped bands of $b+1$ weights and their compositions with the supplied trace entries. Suppose every class pair has, for every pair of laws, some test on the joint list of size at most $`n^{C'}`$ with directed advantage at least $`n^{-J}`$. Then each class pair has an exact polynomial separator. This is [SYNTH (3) for two positions](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md#positive-tests-and-implications).

In detail use the finite minimax theorem on pairs of original words against tests of their positive images, with payoff the difference of test bits. Only the two marginal laws enter expected payoff. Thus a mixture of tests attains at least that advantage on every pair. For $`R=\lceil 8(2m+1)n^{2J}\rceil`$ independent draws, Hoeffding's bound gives failure probability at most $`2^{2m}\exp(-R n^{-2J}/2)\lt1`$ for the event that some pair fails strict order by total votes. A positive count threshold separates every pair of words in the two classes at price $`Rn^{C'}+O(R^2)`$. Gluing and preprocessing have one polynomial price, so fix $E$ larger than the resulting exponent. Hardness now gives one class pair and **one** pair of laws satisfying (4), even at the larger test price.

At the three fixed stages, if the true address is larger, a unary wire separates. If the false weight is at most the true weight plus $b$, use the clipped short interval starting at the true weight. It rejects every false word below the start as well. This proves the two order constraints of (2). Subtract the lower sum from the upper to obtain the third. At unpinned stages all cuts of $`w_j+(b+1)h(z_j)`$ are positive at the larger test price. Indeed cut $t$ is the clipped answer from $`t-b-1`$ through $`t-1`$, truncated to the data cube, with the corresponding exterior constants. Sum (4) over these at most $`m+b+1`$ cuts. Since each word at that stage keeps its original answer, the expected weight claim follows. No joint fixing of the entire sequence of integer labels is assumed.

## Force the same large drop at a fixed address

By (2) we have

```math
 u=m-w\le u_i^+\le u_i^-\le v=m+r-W .
```

On the true class the head still rejects on bit zero at the smaller address $u$. Thus its low test needs a one. The child sum there cannot overflow because at $`u_i^+`$ the next node stayed inside. Consequently its data at $u$ are true and $`m\le q+a\le m+s`$. On the false class at $v$, the head still accepts on bit one. Its upper test therefore needs a zero and the returned sum is at most $m+s$. At the smaller address $u$ the returned data remain false and the same upper bound holds. Applying the two order tests again to the fixed labels gives $`c\ge a`$ and $`Q\gt q+b`$. Subtract the sum bounds to obtain (3).

At the new low argument, monotonicity and (5) give $`w-q\ge p/(2d)`$. Hence $`a-u\ge w-q`$. On each false word, write $`C_v`$ and $`Q_v`$ for the returned address and weight at $v$. Then

```math
 C_v\ge c\ge a,\qquad
 C_v-v\ge p/(2d)-r,\qquad
 Q_v+C_v\le m+s .
```

Thus $`W-Q_v\ge C_v-v+r-s`$. At the common $u$, $`Q\le Q_v`$ and $`c-u\ge a-u`$. Finally $`p/(4d)\ge r`$ eventually because $`p\ge Km/\tau`$, $`d=O(L)`$ and $`m=\Theta(L^2(\log L)^3)`$. This proves all stated size and address bounds. One can also test the answer at the false upper address jointly with the true low answer by supplying $u$ on weights up to $w$ and $v$ on weights above $w$ using positive thresholds.

## Why sizes alone do not suffice

Take $`h=x_1`$ and $`1\le s\lt r`$. Keep the first $s+2$ coordinates and use constant address $m-1$. The head reads one scalar. All true inputs have at least one retained bit, and false inputs keep at most $s+1$, so the tests hold. With enough room, use a true word of weight $p$ keeping one bit and a false word of weight $p+r$ keeping $s+1$. All large drops and shifts occur at step zero and the trace remains inside. The order constraints hold for $`b\lt s`$. Yet a single wire separates the original and retained words. The simultaneous hardness in (4) matters.

Run `python3 -B move.py` in this directory. [The replay](move.py) checks 8,166 shifted grids, 562,626 paths with starts, 30,625 integer bindings including 4,249 large shifts, and 3,384 easy pairs through 19,474 paired nodes. [Move.lean](Move.lean) checks the first-crossing bound, label alignment and arithmetic after changing the address. The conditional asymptotic argument, the gluing and the probability statements remain hand proofs.
