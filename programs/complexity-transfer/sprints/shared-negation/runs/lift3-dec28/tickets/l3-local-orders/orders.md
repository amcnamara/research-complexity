# Ordered observations with both earlier replies

**PRODUCT · circuit · candidate.** One adaptive observation tree has one coupling on the actual residual laws. Both earlier replies may determine the next measurement. The cost is the size of a single positive producer and the branching needed to separate a forbidden rectangle. This gives a direct sufficient test for the mean inequality, including the case in which a protocol is free to ask different questions at different raw weights.

## Budget and target

Use [the brief](../../../../SPRINT.md) and [ordered split experiment](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Freeze the labelled four-regular split graph, requests, ordering, matching and first-core singleton charge before the circuit. With $`P=16v`$, accept the full upward closure $U$ of coherent edge rows and reject the full downward closure $V$ of words from common two-entry tables satisfying the local charge equations. Require zero error, other answers free. Count binary AND, binary OR and unary NOT gates once each physically, including all input complements and shared producers. Inputs, constants, wires, fan-out and depth are free. All decisions are nonuniform. Keep the three Lift2 lower inputs of induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree on that side of the comparison.

Use the [reviewed regional pair](../l3-review-projections/review.md) at `e19221cea2f5b9a84a12e56f9555f32cd008740c`. Write $`Z=\{(F_-,F_+)=(0,1)\}`$, $`X=U\cap Z`$, $`Y=V\cap Z`$. For arbitrary laws $`\mu,\nu`$ on $`X,Y`$ put

```math
 \ell=\log_2 P,\quad L=\log_2\ell,\quad
 t=\delta_s=\max_T(\mathbb E_\mu T-\mathbb E_\nu T),\quad
 \Delta=\mathbb E_\nu|y|-\mathbb E_\mu|x|,\quad D=\Delta+Pt,
```

where $T$ ranges over monotone binary AND/OR circuits of size at most $s$ on raw inputs, including constants. Take $`s=P^5`$ unless specified. By [the nonempty star bound](../l3-mean-gap/return.md#the-test-on-any-two-laws) at `4af97f007b257a75ae934749ec19be1442ac3a09`, $`D\ge vt`$. Indeed each star OR is one on both signs by local feasibility. Its price $t$ is at most the sum of its raw prices $`t+\mathbb E_\nu y_i-\mathbb E_\mu x_i`$ by the conservation of the sum at AND/OR pairs and nonnegativity. The base target is [inequality (9)](../l3-linear-data/laws.md#one-ordinary-monotone-test-at-a-time) at `1fc08feefef269682029e9d81547580ee59227a2`,

```math
 D\ge W(1-t)\qquad\text{for every pair of laws}. \qquad (1)
```

## The observation game

First read **both** counts $`a=|x|, b=|y|`$. Reject a pair as soon as $`a\gt b`$. Optionally stop and regard the pair as ordered when $`b-a\ge h`$ for a chosen positive integer $h$. For the remaining ordered counts run an arbitrary tree chosen by $`(a,b)`$. A node may ask both words the same increasing Boolean measurement $B$, rejecting the pair at answer $`(1,0)`$. It may also request one arbitrary private bit from **one** word, without rejecting at that step. Otherwise continue on the observed answer or ordered answer pair. Any reached terminal keeps the pair. Measurements at later nodes may depend on both complete earlier records. Any signaling of a private choice has to be included among the replies. A fixed list is a special case. The relation of kept pairs is denoted by $E$.

Assume all the two-word measurements together have a positive producer of size $S$. Let $`N_2,N_1`$ be the numbers of two-word and one-word nodes summed over trees for all count pairs at which a tree is used. Count histories separately in these two numbers. A sufficient budget for the following conclusion is

```math
 S+3N_2+N_1+P(P+1)+(P+1)^2+3(P+1)\le s. \qquad (2)
```

There is a coupling of the **whole words** with mass outside $E$ at most $t$. Moreover a tree of depth $k$ after counts is permitted with $`N_2+N_1\le(P+1)^2 3^k`$, or at most $`(P+1)h\,3^k`$ under the early stop. In particular even $`k=\lfloor\ell\rfloor`$ with arbitrary branching and no early stop has room at $`P^5`$ for $`S\le P^5/2`$ eventually. The private bits need no calculation in (2). That point concerns a proof of existence of a monotone test. Any private bit used as a physical measurement elsewhere must meet the stated measurement budget.

**Proof.** For any relation $E$ on two finite sets, the minimum mass outside it equals

```math
 \max_{A\times B\ \mathrm{disjoint\ from}\ E}
    (\mu(A)+\nu(B)-1). \qquad (3)
```

Allow empty sets. Send mass through allowed edges with the marginal capacities at the ends. A finite minimum cut can be taken with all neighbors of the retained rows on the source side. Its capacity is $`1-\mu(A)+\nu(E(A))`$. Complete a maximum allowed flow arbitrarily on leftover mass. This proves (3), also immediate in the other direction by the union bound.

Take any forbidden $`A\times B`$. On a fixed ordered count pair consider the restricted row and column pools. At a terminal one pool must be empty, so a constant separates them. An arbitrary row bit costs only the OR of its two child separators, since each must reject the whole column pool. Use AND for a column bit. At a measurement $H$ let the three child separators be $`C_{00},C_{01},C_{11}`$. Use

```math
 (C_{00}\land C_{01})\lor(H\land C_{11}).
```

Rows answering zero pass both first tests, rows answering one pass the second term. A column answering zero fails $`C_{00}`$ and $H$, and one answering one fails $`C_{01}`$ and $`C_{11}`$. All child pools are rectangles by the common history. This charges at most three gates per ordinary node, reusing the producer. Write $`C_{ab}`$ for the separator obtained. Stopped large-gap pairs have an empty pool on this rectangle.

Finally OR over $a$ the conjunction of $`[|z|\ge a]`$ and the $`C_{ab}`$ for every $`b\ge a`$. On a row use its own $a$. On a column every eligible $a$ faces the test at the actual $b$. A triangular threshold table and the last two terms of (2) suffice to combine all count pairs. The resulting positive bit has advantage at least $`\mu(A)+\nu(B)-1`$. This proves the coupling claim. In the opposite direction asking a single best test already forces failure mass at least $`\delta_s`$ if that producer is allowed. These size allowances differ by the positive assembly cost.

For a fixed list of $k$ tests together with the count one can instead charge at most $`S+P(P+1)+(k+2)2^k`$ per increasing event. For every exact list mask store its least admitted count, using an impossible threshold if needed. OR its count guard AND the positive entries of that mask over the masks. This is exact by upward closure. Apply (3) and take the upward closure of the observations of the row pool. It misses the column pool on a forbidden rectangle. Thus more simultaneous tests can be accommodated when choices are fixed. In all versions the coupling is chosen **after** the specific list or tree. Conditioning a coupling on one observed history does not grant the original bound on every new continuation.

## What would suffice

Suppose that for each pair of laws we can choose a tree meeting (2) such that **every** coupling has mass at least $`\rho`$ on pairs rejected by the tree or satisfying $`b-a\ge h`$. For the coupling just proved, at least $`\rho-t`$ mass has an ordered increase of at least $h$. The cost of negative count differences on rejected pairs is at most $`Pt`$. Consequently

```math
 D\ge h(\rho-t),\qquad D\ge vt,\qquad
 D\ge \frac{h\rho}{1+h/v}. \qquad (4)
```

This also works for a lower bound $`h\rho`$ on the mean of $`\min(h,b-a)`$ on kept pairs plus $h$ times the rejected mass. For (1) take $`W=\lfloor h\rho/(1+h/v)\rfloor`$. Equivalently it would suffice to challenge only putative violating pairs, for which $`t\lt W/v`$. The tree must be chosen **before** the coupling. Allowing the tree to depend on a presented pair of full inputs would make it trivial to ask a differing port.

Two controls delimit this argument.

* For every equal count pair $`(a,a)`$ query the signed span answer clipped to count $a$. Above that count return one and below it zero. At equality replace each negative raw input by the threshold at $a$ on the other positions. Use both polarities of internal gates by De Morgan. The [rank and span construction](../l3-linear-data/return.md#the-joint-physical-price) at `ee958e882af4c8bdeb1493d3672acc638de13ac8` uses one physical column per raw port, equal to the vertex charge times the target vector plus the four addressed edge basis vectors. A coherent row sums to the target and a covering table annihilates all enabled columns while taking one on the target. Binary elimination costs $`O(P^3)`$ as in [the projected budget](../l3-projected-budget/budget.md#physical-circuit-cost) at `812d6c58bf954295bbc902deddfc45780f44b82a`. Even repeating the entire calculation per count costs $`O(P^4)`$ in (2). Thus on all kept pairs the count strictly rises, proving $`D\ge 1-t`$. This argument by itself forces only one step. A single-weight test always returns an ordered pair across two different ordered weights.
* The [logarithmic hidden failure](../l3-mean-gap/hidden.md) at `5bf60450c1c773a2e03d280c593bd7930de101fa` has $`D=\Theta(\ell)`$ at $`s=P^5`$ under the three lower inputs. It admits no global order coupling, since even one sign from each side is incomparable in that direction. But every tree in (2) has an ordered coupling except mass at most $`P^{-2}`$. In fact arbitrary joint laws on the successful simultaneous product versus **any** residual negatives admit a tree forcing a logarithmic rise or rejection everywhere. Use a predicate per logarithmic piece and require the fixed ones, ignoring fixed zeros. It is sound on all negatives because success supplies a coherent word below the input. By [the local comparison](../l3-mean-gap/return.md#what-this-proves-on-the-installations) at `4af97f007b257a75ae934749ec19be1442ac3a09`, at each cut $k$ one positive test agrees with the answer throughout $`[k-h,k-1]`$ for $h$ a small fixed multiple of $`\ell`$. For clarity, compute the clipped counts on each piece of $`O(\ell)`$ positions with fewer than $`P^{1/4}`$ states and polynomial in $`\ell`$ gates per state. Shift each by the count outside that piece. At a single cut each outside table costs $`O(P^2)`$, including selection of the shifted constants. AND the resulting bits and fixed-one requirements. The price for **all** $`P+h`$ cuts is $`O(P^4)`$ since there are at most $P$ pieces. At ordered counts with gap below $h$ ask cut $`b+1`$. This calculation uses no independence between pieces. It explains why the earlier hidden failure cannot obstruct (4) at sublogarithmic $h$.

## Full physical return

For $`1\ll W=O(\ell)`$ in (1) write $`u=\lfloor W/2\rfloor`$, $`M=P+W`$ and $`N=\lceil32(P+1)M^2/(W-u)^2\rceil`$. The [parent sampling implication](../l3-linear-data/laws.md#one-ordinary-monotone-test-at-a-time) uses finite minimax to obtain one mixture of positive tests with mean $p$ for which $`Mp(z)-|z|`$ has gap at least $W$ on every positive versus negative residual pair. Fix $N$ draws approximating every mean to $`(W-u)/(4M)`$, by Hoeffding and the union bound on the whole cube. A count table and a nondecreasing lookup on that empirical count subtract the largest negative empirical score, floor and clamp, giving one integer min/max answer at least $`|x|+u`$ on $X$ and at most $`|y|`$ on $Y$. No sampled error survives.

As in [the shared selector](../l3-linear-data/return.md#the-joint-physical-price), take $`b_0`$ the smaller of $u$ and the reviewed logarithmic width, $`m=1+\lfloor P/b_0\rfloor`$, $`K=2^{\lceil\log_2 m\rceil}`$. One padded selector with $`\log_2 K`$ NOTs generates the flags of the quotient by $`b_0`$. Apply the cut at the next multiple of $`b_0`$ to the min/max answer, obtaining $G$, and reuse these flags in both reviewed tests. Output $`F_-\lor(F_+\land G)`$ with two final gates. This is correct on both full closures. A sufficient total cost is

```math
 Ns+N(N+1)+2N+P(P+1)+4(K-1)+m+O(P^{7/2})+2 . \qquad (5)
```

At $`s=P^5`$ the total is $`O(P^8/W^2+P^6/W^4+P^{7/2})=o(P^8)`$. At $`s=O(P^a)`$ any fixed exponent at least $`\max(a+3,6)`$ suffices. From (4) at $`h=\Theta(\ell)`$ a forced mass of order $`1/\sqrt\ell`$ gives $`\ell-L/2+O(1)`$ NOTs, constant mass gives $`\ell-L+O(1)`$, and even order $`L/\ell`$ gives $`\ell-\log_2 L+O(1)`$. A supplying subsequence yields only that subsequence. General observation trees forcing these gains on the full residual remain open.
