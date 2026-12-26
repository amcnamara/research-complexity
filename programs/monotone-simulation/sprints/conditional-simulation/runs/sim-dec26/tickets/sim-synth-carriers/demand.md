# A simultaneous obstruction even for matchings

**Conditional on eventual ordinary polynomial size for native HALF-CLIQUE (HC).** This is a counterexample to direct thinning at the assigned gap. It works with the [actual weak lists (14)–(15)](https://github.com/amcnamara/research-complexity/blob/265f1a01be00c4383f30ee6ffa2d92641fb93338/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/weak.md) in their [matching version (28)–(30)](https://github.com/amcnamara/research-complexity/blob/4b62f57a1deddde82c4d9176ae9e5afc1ef2cecb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/matching.md), with one additional polynomial guard. It resolves the single-winner issue left open by the incidence count (30) **for these guarded presentations**.

## Guarantee

Use [TABLE's model](https://github.com/amcnamara/research-complexity/blob/e087e4d1883ea50806820580084805e106c6d2d6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/alternatives.md) at each large order $V$, with $`N=\binom V2`$ labelled edges, $`K=\lceil V/2\rceil`$, $`N/3\le w\le 2N/3`$ integral and $`g=\lceil\sqrt{\log_2 N}\rceil`$. One signed answer is a binary positive DAG on genuine rails $`(Y,\bar Y)`$. Charge all gates including NOTs to supply the negative rails. Constants, wiring and fan-out are free. A proof records its set $T$ of distinct requested negative inputs. Its price on a nonempty set $P$ is $`|T\cap P|/|P|`$. Equivalently one can minimize over subsets of genuine negatives that suffice for acceptance. Every alternative must reject every false graph of weight $`w+g`$. One winning alternative per true graph of weight $w$ suffices.

Fix any positive $`\beta,\gamma`$ with $`\beta+\gamma\lt1/2`$. Put

```math
m=\lceil N^\beta\rceil,\quad
L=\lceil8(N+1)N^\gamma\rceil,\quad
\epsilon=N^{-\gamma},\quad R=\lfloor N\epsilon/16\rfloor .
\qquad (1)
```

There is one polynomial list of $L$ signed circuits with specified $m$-edge matchings. Each circuit is **exact on the whole cube**. On **every** true input the mean of the least prices on the respective matchings is at most $`\epsilon`$. Nevertheless the following hold.

* For every single star forest $F$ there is one true $Y$ at $w$ on which **every** proof of **every** entry requests **every** label in $F$. This also holds for their paid OR. Thus even changing the price sets to arbitrary nonempty subsets of this $F$ gives price one on that graph. Deleting entries, duplicating them or suppressing arbitrary negative inputs cannot restore a cheap winner.
* Fix any polynomial list of new price sets that are star forests of polynomially growing size, with union of size at most $R$. There is one low true graph forcing price at least $`1/4`$ on **all** of them for **all** surviving proofs. In particular this applies to retained subsets of the matchings spread over up to $`\lfloor R/(V-1)\rfloor`$ forests. It also applies to subsets of polynomially growing size of a common pool without forest structure, as shown below.

The graph can depend on the proposed thinning. These claims allow only inherited proofs on the same labelled input. They say nothing about the cost of removing a guard by redesign or moving to different graph inputs.

## Encode a set while preserving a true graph

Let $`t=R\lceil\log_2(N+1)\rceil`$ and $`d=\lceil(2m+2)\log_2(N+1)\rceil`$. Use $R$ slots for addresses, ignoring invalid names, repetitions and a blank symbol. Fix a block $B$ of graph positions given by a $`b=2\lfloor V/128\rfloor`$ regular graph on the $V$ vertices, for example cyclic distances one through $`b/2`$. There exist two binary linear maps on the block, a $d$-bit check $D$ and a $t$-bit message $M$, with these simultaneous properties.

1. Any two distinct valid blocks (check zero) differ in more than $`2m`$ positions.
2. For every $K$-set of vertices with internal edge set $I$ and any list naming an edge set $U$ disjoint from $I$, there is a true graph $Y$ at $w$ containing $I$, disjoint from $U$, with valid block and that very message.

Choose all rows independently and uniformly. The probability of a nonzero word of weight at most $`2m`$ with check zero is at most $`(N+1)^{2m}2^{-d}=o(1)`$, by listing its support. For property 2, set all of $I$ high and all of $U$ low. The number of free positions of $B$ is at least

```math
f=b\lfloor V/2\rfloor/2-R=\Omega(N).
\qquad (2)
```

Count incidences outside the $K$ vertices and divide by two before removing $U$. The joint map is onto on those free columns unless some nonzero combination of its rows vanishes there. Union over at most $`2^{V+t}`$ choices of vertices and message gives failure probability at most $`2^{V+2t+d-f}=o(1)`$. Here $`t+d=o(N)`$. Fix one successful pair of maps. Offset the fixed columns, prescribe the zero check and the desired message, and fill the remaining graph positions to weight $w$. This is possible since

```math
|I|+|B|\le N/3,\qquad N-|B|-R\ge 2N/3
\qquad (3)
```

eventually. This argument concerns the existence of low test inputs.

## A guard that works at every weight

Fix the matching list of (28) with the first bound tightened to $`\epsilon/2`$. To see the slack, use the same sample count and the bound $`o(\epsilon)\le\epsilon/4`$ from (14) with (29). The failure probability in [TABLE (2)](https://github.com/amcnamara/research-complexity/blob/e087e4d1883ea50806820580084805e106c6d2d6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/alternatives.md#sampling-and-paying) is at most $`2^N\exp(-(2\ln2-1)L\epsilon/4)=o(1)`$, since $`2(2\ln2-1)\gt\ln2`$. The edge load bound $`2Lm/N`$ still holds simultaneously. This uses the exact full-cube construction at 265f1a01b. In (29) the conditional marginal after $i$ included disjoint labels is $`(m-i)/\binom{V-2i}2\le m/N`$ eventually since $`4m\le V-1`$. Thus the matching replacement works also beyond the range where conditioning arbitrary samples to be matchings is cheap.

For each entry $j$ examine the block **outside** its matching $`E_j`$. If this partial word admits a valid block, decode its message. Otherwise use an empty list. On **any** input, all entries finding a valid block find the same one, since two such blocks could differ only inside the union of two matchings. If the actual block is valid, they all find it. The test has polynomial ordinary size with this fixed erasure pattern. Indeed the columns of $D$ on the erased positions are independent by property 1. A fixed left inverse gives the possible erased bits from the check contribution of the outside bits. Test consistency by recomputing the check, and use the resulting block for $M$. All matrices are fixed wiring.

Using the genuine outside pairs, implement both signs of this circuit by positive AND and OR via De Morgan duals. Let $`P_{je}`$ indicate that $e$ is **not** listed. Replace answer $`H_j`$ by

```math
H'_j(x,z)=H_j(x,z)\land
\bigwedge_e\left(P_{je}(x_{\bar E_j},z_{\bar E_j})\lor x_e\lor z_e\right).
\qquad (4)
```

The new guard is always true on genuine inputs. On a valid block every listed absent edge must be requested on every proof, since the other two disjuncts vanish even on the genuine rails. There is no weight test needing cheap negative access below $w$. Computing the linear forms by parity trees, comparing addresses to constants, forming all guards, duplicating and ORing costs at most $`\sum_j |H_j|+O(LN^3)`$ gates, including input NOTs. Earlier charges include the history, branches and fallback of (15).

For an arbitrary true $Y$, let $U$ contain the absent labels named by the common completion, or none if no completion exists. Each entry can pay for all outside negatives, keep its previous best proof and supply $`U\cap E_j`$. The added mean price is at most

```math
\frac{1}{Lm}\sum_j |U\cap E_j|\le\frac{2|U|}{N}\le\epsilon/8.
\qquad (5)
```

This includes words with invalid blocks. Equation (1)'s price follows.

## A common losing input

For a given forest $F$ choose a $K$-set of independent vertices by taking a larger color class in its bipartition and trimming. Use property 2 with $`U=F`$ since $`V-1\le R`$ eventually. The resulting $Y$ forces the whole forest by (4). This argument works also for arbitrary forests. For any $j$, suppressing even one of these compulsory negative inputs kills its acceptance. A surviving proof still contains them all.

For the pool statement, let $A$ be the union. Select $K$ vertices so that at most three quarters of each proposed set $P$ lies inside. For star forests, first choose vertices independently at rate $`K/V`$. Conditional on center choices, the internal count is bounded by a binomial random variable with $`|P|`$ trials at that rate because the leaves are distinct. The upper tail is exponentially small in $`|P|`$. Conditioning on exactly $K$ vertices costs at most $`V+1`$ by the mode bound. This suffices simultaneously by the union bound.

Even for arbitrary $P$ with $`s=|P|`$, first expose vertices of degree greater than $`s^{2/3}`$. Edges between them number at most $`2s^{2/3}`$. Each other edge has conditional probability at most $`K/V`$ to be internal. On the remaining vertices the sum of squared coordinate changes is at most $`2s^{5/3}`$. The bounded differences estimate as in [TABLE (25)](https://github.com/amcnamara/research-complexity/blob/e087e4d1883ea50806820580084805e106c6d2d6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/reach.md#large-sets-even-with-many-alternatives) gives failure probability $`\exp(-\Omega(s^{1/3}))`$ before conditioning on the size. Again all tests pass together. With $I$ the resulting internal set, use $`U=A\setminus I`$ in property 2. Every proof on that graph pays for $`P\setminus I`$ simultaneously.

**Sharp pool exponent when $`\beta\ge\gamma`$.** Conversely for any such list with at least one winner of price at most $`\epsilon`$ per low true graph, retain each ambient label independently with probability $`N^{-\gamma+\eta}`$, for fixed $`0\lt\eta\lt\gamma`$. With positive probability the pool has size at most $`2N^{1-\gamma+\eta}`$ and each matching retains at least half its expectation, at least $`N^\eta/2`$ positions. Use Markov for the first test and binomial tails with a polynomial union bound for the others. Every original winning proof has price at most $`2N^{-\eta}`$ on its retained set. This sharpness concerns the total union when each entry keeps its own matching. An arbitrary pool need not be a common forest.

**Exact masks.** When $`\beta\lt\gamma`$, suppress all negatives on each matching in its own entry. Every copy is still sound. By the price bound, on each true word at most a fraction $`m\epsilon`$ can fail. The OR remains exact and uses at most $`\sum_j(|H'_j|+1)`$ gates. On the losing graph for $F$, **every** entry meeting $F$ fails. The many successes there all avoid $F$. For general exponents use a uniform $`\lfloor N^\alpha\rfloor`$-subset of a uniform entry's matching for $`0\lt\alpha\lt\min(\beta,\gamma)`$. The failure probability is at most $`N^{\alpha-\gamma}`$ by a union bound on a fixed least-price proof for that entry and graph. As in [TABLE (4)](https://github.com/amcnamara/research-complexity/blob/e087e4d1883ea50806820580084805e106c6d2d6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/alternatives.md#in-the-power-regime-no-exceptions-need-be-purchased), $`\lceil4(N+1)N^{\gamma-\alpha}\rceil`$ sampled copies, each charged at most $`1+\max_j |H'_j|`$, suffice for failure fraction at most $`2N^{\alpha-\gamma}`$ on every true word. The same veto applies whenever the mask meets the forest. Neither assertion requires any larger rejection gap or external hardness assumption.

## Checks

[Demand.lean](Demand.lean) checks the load double count, compulsory request inheritance under masks and the pool count. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero reported only `propext`, `Classical.choice` and `Quot.sound`. [demand.py](demand.py) checked all 562 six-vertex star forests, 101,160 price and mask cases, 9,450 vetoed full masks and 1,024 tiny translated maps. Of 178 large even and odd orders, 171 met the explicit rank union margin and seven were too small. These checks leave the decoder existence, circuit realization and asymptotic estimates as hand arguments. From this directory with the sibling Mathlib checkout, run

```sh
python3 -B demand.py
sourceFile="$PWD/Demand.lean"
(cd ../../../../../../../../../math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$sourceFile")
```
