# Recovering the end of an adaptive table scan from two states

**Supervisor deduction · 14:05 UTC alignment · candidate for [redesign](../../../../../OBLIGATIONS.md).** In the [hour two argument](start_layers.md) the report paid for an absolute exit layer. A state at the next possible start determines how many table cells were consumed. This also works when the set of possible starts depends on the actual table. The result below prices that set. Combining the new estimate with the [randomized width argument](https://github.com/amcnamara/research-complexity/blob/dbb9182691e6ef17a1f7981e5ad644c9f9062bb9/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-width/proof.md) gives matching bounds throughout the range.

## Task and bound

Let $`h=2^n`$, $`n\ge1`$ and $`N=h+2n`$. On every pair of $n$-bit strings $x,i$ and every $h$-bit table $V$, output $`[x=i]V_i`$ with probability at least $`2/3`$ per fixed input. A public seed is drawn independently. Given seed, layer and state, the program names one wire. Its value determines the transition. Every path uses every wire once. Layers, descriptions and computation are free. Peak storage $s$ counts all control, including the answer state. Put $`u=\max(1,s)`$ and pad each layer to $`W=2^u`$ labels.

For a fixed seed and a fixed table, run all $h$ equal-address inputs $`x=i`$. Let $S$ be the union of the layers at which any of these paths **starts** a nonempty run of table reads. Count the first layer if applicable. Bound $`\mathbb E|S|\le K`$ under the seed and a uniform table, for $`1\le K\le h`$. This is weaker than taking the union over all inputs separately for each seed.

With $H_2$ the binary entropy in bits, I obtain

```math
(1-H_2(1/3))h\ \le\ K\log_2(eN/K)+2u\,2^u K . \qquad (1)
```

Set $`R=h/K`$ and $`g=\log_2(1+R)`$. With absolute constants, the optimal peak storage $`s_*`$ satisfies

```math
2^{s_*}=\Theta(n+R/g),\qquad s_*=\log_2(n+R/g)+O(1). \qquad (2)
```

In particular, for $`R\ge n\log_2(2n)`$ the optimum is $`\log_2 R-\log_2 g+O(1)`$ bits. The whole of (2) holds also under the stronger cap on the union over **all** inputs, even if that cap must hold for every seed. For example at $`K=\lfloor h/n^2\rfloor`$ this gives $`2\log_2 n-\log_2\log_2 n+O(1)`$ bits. The earlier absolute-layer report gave only $`\log_2 n-O(1)`$ as a lower bound there.

## Encoding an exit without a clock

Number the reads from zero, so the terminal layer is $N$. Fix the seed. At each reachable node $`(t,a)`$ the set of wires already read is determined by the layer and state. Indeed, complete two histories at this node with zeros on their respective unread wires. Both follow the same suffix of wire names since all future reads must be fresh. Exhaustion shows that their unread sets agree. This uses the full domain, even though the report will only answer diagonal queries. It is the [read-set argument](https://github.com/amcnamara/research-complexity/blob/fa4e86bb078a0c6d9ade29370b4714145bed8783/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-width/width.md#what-a-state-fixes) and needs no correctness hypothesis. In particular the number $`C(t,a)`$ of consumed table wires is public. It can be computed by enumeration.

Send the set $S$. For each $`t\in S`$ let $b$ be the next member, or $N$ if none. At layer $t$ include a record for **every** state $a$ that occurs on a diagonal path about to read a table wire, including paths continuing a run begun earlier. Pad all other slots with zeros. Choose one such path as a witness. Follow it to the first address read at or after $t$, stopping at $b$ if that comes first. Call this layer $v$. Send two labels, the state $c$ at $v$ and the state $d$ on the witness at $b$.

The pair $`(v,c)`$ is forced by $`(t,a)`$, the table and the boundary, since the intervening reads see only table bits. If $`v\lt b`$ every read from $v$ up to but excluding $b$ is an address read. Any return to the table there would be a new start strictly between consecutive boundaries. Consequently

```math
v=t+C(b,d)-C(t,a).
```

The label $d$ may depend on the witness address. Only its count is used. The decoder recovers $v$, jumps to $`(v,c)`$ and performs actual address transitions using its own index. If that jump lands at $b$ in a continuing table run, another record exists there. Every jump advances. Induction recovers the original answer for each diagonal input. Counting just paths which start a new run at $t$ would leave some of these jumps undefined.

## Cost and range

Given the seed, each of the $h$ fair independent table bits has a predictor from this report with average error at most $`1/3`$ over table and seed. The binary error bound and subadditivity force conditional report entropy at least $`(1-H_2(1/3))h`$. For the set, use its $N$ membership indicators. If their unconditional probabilities are $p_t$, its conditional entropy is at most

```math
\sum_t H_2(p_t)\le\sum_t p_t\log_2(e/p_t)
\le K\log_2(eN/K).
```

Use zero for a zero summand, concavity and monotonicity in the total mass up to $N$. Conditioned on seed and set, the padded records cost at most $`2uW|S|`$ bits. This proves (1) without assuming a fixed length for the entire report.

Since $`N\le 2h`$, for sufficiently large $R$ the set term is at most half the left side. Thus $`u2^u=\Omega(R)`$. Splitting at $`u=g`$ forces $`2^s=\Omega(R/g)`$, with bounded $R$ covered by the trivial one-state lower bound.

**The second lower bound.** The [REDESIGN proof](https://github.com/amcnamara/research-complexity/blob/dbb9182691e6ef17a1f7981e5ad644c9f9062bb9/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-width/proof.md#a-width-bound-after-fixing-the-table) at `dbb9182691e6ef17a1f7981e5ad644c9f9062bb9` gives $`2^s=\Omega(n)`$ on exactly the same diagonal distribution, without a start cap. I checked the hypotheses and counting argument. Fixing the table still lets all unequal address pairs run. Before identifying the two copies, every path in the reachable graph therefore has at most $`2n`$ binary tests, the others having only one successor. A spanning tree preserves all test nodes. At a split the subtree ending first loses one unit of width because the other occupies every overlapping layer. The binomial leaf bound counts the tests. The report then uses the original graph with merges, so the spanning tree need not preserve outputs. A common seed and table suffice to define both reports. They are alternative descriptions of the same answer vector, each subject to a lower bound separately. Taking the maximum gives the lower half of (2).

**Construction.** For the upper half use the [prefix and block scan](https://github.com/amcnamara/research-complexity/blob/fa4e86bb078a0c6d9ade29370b4714145bed8783/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/start_layers.md#upper-bound-by-selecting-a-subtable) with $`r=\max(0,\lfloor\log_2(K/3)\rfloor)`$ leading bits and $`d=n-r`$. The construction gives at most $`3\cdot2^r-2`$ starts over the full domain and width $`O(r+1+2^d/d)`$. Its local time calculation only requires $`2d\le2^d`$, valid for every $`d\ge1`$. As $`R\le2^d\le6R`$ and $`d=\Theta(g)`$, this proves (2). For the stated matching range, $`R/\log_2(1+R)`$ increases with $R$ and is already $`\Omega(n)`$ at the threshold.

## Checks and limits

Run `python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/scan_boundaries.py`. The [test](scan_boundaries.py) exhausts all tables and diagonal addresses for 36 small adaptive programs on $`1\le n\le3`$. It checks 25,440 decoded paths, 46,191 early stops, 50,171 jumps into continuing scans and 19,874 uses where a different witness label still gives the right count. These programs test simulation independently of answer correctness. The proof and asymptotics are by hand.

The [fixed-order review](https://github.com/amcnamara/research-complexity/blob/fa4e86bb078a0c6d9ade29370b4714145bed8783/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-permutation/review.md) applies to permutations chosen before the data. It does not certify this deduction. The additional linear width bound comes from the new REDESIGN argument, which was still under development at this snapshot. Without that input, (1) and the matching range $`R\ge n\log_2(2n)`$ stand on their own. The deterministic exact proof has a stronger correctness assumption and cannot supply this step. Independent review and priority remain open. These are retained-state costs with a free layer number. No inference for general computation follows.

## Alignment with other models

I checked 21 suggestions covering 20 published files against main at `ef817cd9c38aa7de8ab04bf728b99cd4820947d6`. None supplied a further implication. In particular, the [carried-state test](https://github.com/amcnamara/research-complexity/blob/ef817cd9c38aa7de8ab04bf728b99cd4820947d6/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-source-carry/scope.md) uses a prescribed bit order and separates a padded family from a circuit catalogue. Its error exponent does not price retrieving an arbitrary indexed bit. The [choice-site result](https://github.com/amcnamara/research-complexity/blob/ef817cd9c38aa7de8ab04bf728b99cd4820947d6/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-update-choice/comparison.md) counts distinct edited sites and local choices with unbounded travel. Neither count bounds the simultaneous states per layer here.

For the separate one-head investigation, the [common layout example](https://github.com/amcnamara/research-complexity/blob/ef817cd9c38aa7de8ab04bf728b99cd4820947d6/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-synth-layout/result.md) requires two streams in a specified order with a late selector. Applying it to the [signed correction](https://github.com/amcnamara/research-complexity/blob/ef817cd9c38aa7de8ab04bf728b99cd4820947d6/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-correction/comparison.md) would first require controlling every permissible fixed permutation. Keep the live-input conversion open. No shared article request joined this run to a second program at this check.
