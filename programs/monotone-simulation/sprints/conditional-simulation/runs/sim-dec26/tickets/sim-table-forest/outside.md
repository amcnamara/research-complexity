# Negative observations outside the price set

Here is an obstruction for the [incidence history](incidence.md) even when an accepting proof can omit **all** negative observations made by the history. It applies until either early-step condition fails. It is a bound on genuine probes in this method. A negative observation outside $E$ need not contribute to the proof mass inside $E$.

Take an initial segment of early steps, with the notation of [(6)](history.md). Let $U$ count all distinct negative observations **outside** the price set $E$, and let $`s_*`$ count star centers of $E$ with at least one priced edge. Use the fixed star orientation inherited from $F$. Unpriced queries in and outside $F$ are allowed. The observation order is deterministic given the past replies. For the distributional conclusions the rule may also have arbitrary information on the unpriced graph. To apply the incidence bounds, the queried positions must obey that rule's stated long-candidate test with the actual prior probes.

## A deterministic charge for repeated misses

At any early step about to query an edge touching $c$, let $S$ be any subset of the previously missed neighbors of $c$ in the negative graph $G$. For $`v\in S`$ set $`d_v=\deg_G(v)-1`$. Then

```math
 \sum_{v\in S}(49/100)^{d_v}\le79 .
\qquad (22)
```

Indeed take the uniform candidate. Every candidate contains at least $`K-2b_0`$ free vertices. By symmetry the incidence probability of a free pair is at least $`\binom{K-2b_0}2/\binom V2\ge1/5`$. The factor-16 rule therefore requires probability at least $`1/80`$ of containing $c$.

Condition on containing $c$. Every member of $S$ is out. For any fixed $v$ the conditional probability that all $`d_v`$ other neighbors of $v$ are out is at least $`(49/100)^{d_v}`$. Impose these exclusions one at a time. The free vertices are unaffected since all neighbors are endpoints of negative edges. With the preceding conditions still imposed, a remaining neighbor has no greater inclusion probability than a free vertex by the same interchange as for (20). This probability is at most $`K/(V-2b_0)\le51/100`$. If $S$ is nonempty, $c$ itself is not free.

In each of the resulting candidates swap $c$ out and $v$ in. This is an injection for fixed $v$, and the images for different $v$ are disjoint since the new candidate meets $S$ in precisely that one vertex. They all avoid $c$. Comparing their counts with the candidates containing $c$ proves (22).

Apply (22) at the last priced read of each visited center in the segment, with $S$ its **earlier** missed priced neighbors. Write $D$ for the total number of these neighbors across the centers. Then $`D\ge z-s_*`$. Every earlier negative neighbor counted this way is a different priced leaf. Its other incident negatives are all unpriced, so the sum of the corresponding $`d_v`$ is at most $`2U`$, even with the different stopping times. Sum (22) and use convexity. For $`D\gt0`$,

```math
 D(49/100)^{2U/D}\le79s_*,
 \qquad
 2U\ge\frac{D\log(D/(79s_*))}{\log(100/49)} .
\qquad (23)
```

For the [low law (1)](law.md) and polynomially large $m$, (8) with $`\delta=1/4`$ forces $`z\gt\alpha m/4-h`$ except with the probability (7), whenever $`b\le\alpha m/16`$. Thus if $`h=o(m)`$ and $`s_*=o(m)`$, any such early success requires

```math
 U=\Omega_\alpha(m\log(m/s_*)).
\qquad (24)
```

In fact the same estimate with one charge per outside observation follows on the layout. Restrict the neighbor sets to missed priced **data** positions. The proof of (8) bounds the number of those misses plus $h$ by the same lower bound. All data leaves form a clique of value-one records, so each unpriced negative can touch at most one of them. A fixed polynomial list cannot escape this statement by choosing its entry on the low graph. In particular if the price set is one large star with $`m=\Theta(V)`$, the required number of outside negatives exceeds the early window itself. For smaller sets a polynomial-size circuit could afford these probes. Equation (24) charges observations, independently of whether their negative labels are used in the successful proof.

## A sharp degree test for adaptive orders

For the factor-16 rule set $`j=6`$. For exact maximization set $`j=2`$. In each priced star partition its incident edges into disjoint blocks of size $j$ with a possible remainder. Put

```math
 u_j=\sum_c\lfloor\deg_E(c)/j\rfloor,
 \qquad \pi_j=(\alpha/2)^j ,
\qquad (25)
```

where the sum is over the oriented centers only. For any fixed set and rule, except with probability at most

```math
 2e^{-2\alpha^2m}+(M+1)(B+1)e^{-\pi_j u_j/8},
\qquad (26)
```

**every** cheap proof and every early prefix satisfy

```math
 h+U\ge\pi_j u_j/2 .
\qquad (27)
```

Here cheap means $`b\le\alpha m/16`$ and $`g+1\le\alpha m/4`$ as before.

Use (3)–(4). To analyze the blocks, draw membership in $A$ independently with probability $`B/M`$, then condition on its size $B$. Given that size choose $R$ as in (1). At first give all data edges independent fair values. Postpone conditioning on the number of data ones. Give every block wholly in $A$ a separate independent stream of $j$ fair replies. Use its next bit at the first visit to each new position in that block. Generate the other data independently. Append unvisited addresses in any fixed order after the rule ends. This has exactly the independent data law given the roles. The successive exposures assign fresh independent bits to unused addresses. Neither the outside input nor the rule's allowed side information contains an unobserved bit of such a block.

Call a block marked if it lies in $A$ and its stream has $`j-1`$ zeros followed by one. Before conditioning on the counts the marks are independent, each with probability $`(B/(2M))^j\ge\pi_j`$. The streams can be sampled before the role counts and left unused on invalid counts. The chance of fewer than $`\pi_j u_j/2`$ marks is at most $`e^{-\pi_j u_j/8}`$. Both conditionings together cost at most $`(M+1)(B+1)`$. Add the bad partition probability from (3).

In each marked block either its final positive remains unread, contributing one to $h$ by (4), or it has been probed. In the latter case the preceding $`j-1`$ misses cannot all have degree-one leaves at the last visit by (21). At least one leaf has another incident negative read. This edge is outside $E$, and in this layout it can account for **at most one** marked block. Indeed each such leaf is the value-one record of a different data input. Between two such records the compatibility link is high because they specify different input wires. A negative edge cannot join two of them. This proves (27) for all prefixes together.

In particular with no negative reads outside the price set and $`h=O(1)`$, any polynomial list confined to the early window in which every $`u_j/\log N`$ tends uniformly to infinity fails on some low true graph. This includes a single fixed forest with many disjoint six-edge stars under the factor-16 rule. When $`u_j=0`$, a fixed initial scan of that price set is itself admissible under the length conditions of (21). The charge for a deep terminal still remains. Later histories and unrestricted redesign are outside these early-step conclusions.

## Why an outside miss matters

For a control on incidence alone take $`V=16384`$ with five known missing links from a center to five leaves. A proposed sixth link to a free leaf has incidence below one sixteenth of maximum. A link from the fifth missed leaf to a fresh external vertex is admissible. Give it a negative reply. The sixth center link now has incidence **above** one sixteenth of maximum. [Exact counts](incidence.py) give ratios multiplied by 16 of approximately 0.969577 and 1.279766 respectively. All seven steps can be early, taking $`t\le H_0-6`$. A central true graph can realize this trace by keeping a clique outside the eight named vertices and filling to the desired weight. This check concerns the incidence rule on genuine inputs. No claim is made about the frequency of that extra miss on the low law.

[Conditional ratio checks](Star.lean) · [Finite incidence, disjoint swaps and interleavings](incidence.py)
