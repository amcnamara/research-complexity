# Repeating the corrections on a compressed order

**GUARD · reuse · candidate extension.** Nonuniform interval choices can be optimized repeatedly. A test at a later round can refer to the order produced by earlier tests. Even allowing this, the number of pair tests telescopes, and a single traversal of the old gates suffices per block comparison. On the two [shifted orders](packing.md), a growing improvement using these corrections would require changing at least one chosen range on a linear number of steps in a single descent.

## The allowed operation

Fix one product, with the exact signs, prices and hypotheses from [the packing theorem](packing.md#objects-and-prices). Start with an increasing label $`T_0`$ in $`[0,Q_0-1]`$ on the product. Here increasing means nondecreasing on comparable inputs. It may be an ordinary transcript, the CERT shift or the SPREAD grid, with $`Q_0=Q`$ in that theorem. The following deductions about comparison costs also work without a weight shift. Only the last spacing bound needs it.

At round $i$ partition the entire current integer order of length $`Q_i`$ into $`r_i`$ consecutive ranges. Divide each range into consecutive nonempty cells, of arbitrary lengths. For **each** pair of cells in one range require a monotone test accepting positives in the lower cell and rejecting required negatives in the higher cell. Allow any circuit for each test, including arbitrary sharing, without any demands outside these classes. Take the ANDs over all higher cells to give each cell a positive flag, using one for the last cell. A jointly cheaper set of flags with the same promises also suffices. All are circuits on the logical product wires. The current label and flags can be used nonuniformly to **specify** later classes. They do not become free observations at evaluation.

Replace a range $`[l,e]`$ by $B$ labels where $B$ is the widest cell length in it. Let $A$ be the starting index of that replacement in the concatenation, so $`Q_{i+1}=\sum B`$. In this range let $a(x)$ be the **left end of the first flagged cell**, possibly different from the cell containing $`T_i(x)`$. Set

```math
 T_{i+1}(x)=A+\min\{B-1,\max(0,T_i(x)-a(x))\}. \qquad (6)
```

This label is increasing. Within a range the old label increases weakly and the first flag can only move left on increasing inputs. Between ranges the output ranges are ordered. A positive in this range has $`T_i(x)\ge a(x)`$ since its own flag is set. A negative in it has $`T_i(x)\lt a(x)+B`$ since all strictly earlier flags are clear. With no split in any range the round is the identity, so omit such rounds. There are at most $`Q_0-1`$ remaining rounds.

## Moving a proposed cut back through the rounds

A cut at $t$ must accept positives with label at least $t$ and reject negatives with label at most $t$. At the proposed label $`A+v`$, $`0\le v\lt B`$, take this OR. For each cell of the specified range with start $s'$ ask for its flag AND the **preceding** cut at

```math
 b(s',v)=\min\{Q_i-1,e+1,s'+v\}. \qquad (7)
```

On positives inside the desired upper set, the first flagged term passes since $`T_i\ge a+v`$. On negatives inside the desired lower set, $`T_i\le a+v`$ by the strict upper bound $`T_i\lt a+B`$. All active terms then reject, since $`T_i\le e`$ and every active start is at least $a$. Negatives below the range reject every term. Positives above the range pass by the last flag, even if that cell is short. This is the reason for capping at $`e+1`$. For instance, in $`[0,3]`$ with cells of lengths three and one, at offset two the last term alone would ask for five. An exterior positive of label four with only the last flag would not have guaranteed acceptance.

After $`a_*`$ rounds put $`S=Q_{a_*}`$. With affordable cuts, the usual block argument gives $`m+1\le S`$. Indeed start at top. At each slice the cut at the current final label rejects all negatives. Block hardness forces a lower positive. Save it and continue. Thus $`(m+1)Q_0/S`$ is the effective count. For one round with uniform cell length $`Q_0/2^j`$ and $`r_0=1+\tau(U)`$ it is the original pair count. This construction also permits unequal cells, unequal ranges and repetition on the new virtual order.

### Paying once for all requested targets

We will also want a slice to test additional cuts at several rounds. At any level allow an increasing Boolean request wire for every position of its order. The desired answer is the OR of the requested cuts. Propagate each request backwards to its targets in (7), ANDed with the corresponding flag. OR the wires going to the same target, including requests starting at that level. This is distributivity. Equivalently, any requested mandatory acceptance must generate a mandatory acceptance at the preceding level, and if all active cuts must reject then every preceding request must reject. The flags depend only on the product, so this is acyclic.

At level zero one [tag traversal](cost.md#one-traversal-for-all-the-flags) combines **all** active targets. Here and below $s$ denotes original physical size, $N$ the original number of words and $k$ the original NOT count as in [the cost proof](cost.md). In that traversal use the increasing map of the old tag $`z=2p+y`$ and port weight $w'$ given by

* $z$ on the original order,
* $`z+2\lfloor w'/w\rfloor`$ on the shift,
* $`V(z,w')`$ on the grid when $`V\lt2(D-1)`$, and $`2(Q_0-1)+[V\gt2(D-1)]`$ otherwise.

Each returns exactly $`2T_0+y`$ on required inputs. The last case stretches the terminal comparison of the grid to the padded position. In the traversal, $`\Phi(z)`$ is the OR over all initial positions $t$ of their request wire AND the test that this map is at least $`2t+1`$. Hold the request values fixed while reasoning about a single evaluation. This is increasing in the old tag. At each fixed tag each separate target comparison is a positive weight threshold or a constant.

In fact the **leaf OR alone** suffices in this traversal. At the first double zero all prefix flags die. At the first double one the right child is live and its entire tag interval passes, since the greatest tag in the left child already passes. At any later level a live all-passing node makes the shared supply one, so at least its left child stays live and all-passing. At the last leaf both tag choices pass. This works no matter how the later readings are spoiled. With all rails complementary the usual genuine leaf and output give the answer. One can therefore save the $4k$ sweep gates in this particular traversal. The argument uses the monotone tag table at **every leaf**. It does not drop the guard from a pass with an arbitrary continuation.

### The block budget

Count $p'$ cells in a range of length $l'$ with widest cell $B$. Since $`p'-1\le l'-B`$,

```math
 2\binom{p'}2\le Q_0(l'-B),\qquad
 \sum_{\rm rounds,\ ranges}\binom{p'}2\le Q_0(Q_0-S)/2 . \qquad (8)
```

Thus even implementations without sharing among the pair tests need only a quadratic total number of them, **over all rounds**. Suppose each costs at most $U$. The following sufficient monotone budget includes the extra tests used below. Write $`d=\lfloor5\ell\rfloor+1`$.

```math
\begin{aligned}
 M\ \ge\ &s+P(P+1)+2(N-1)+8NQ_0+P^2 2^{d-1}+1\\[0pt]
 &+\frac{Q_0(Q_0-S)}2(U+1)
 +\sum_{i=0}^{a_*-1}(2Q_iQ_{i+1}+Q_i)+1 . \qquad (9)
\end{aligned}
```

The first line prices the traversal, the small-loss hit and a final OR. The second includes the flags by (8), one AND and at most one OR per incoming request and cell, at most one extra OR per old position for starting requests at that round, and an initial endpoint request. The term using $U$ can be replaced by the actual joint price for all flags. At $`s\le P^8,\ Q_0\le2N=o(P),\ U=P^8`$ the bound fits $`4P^{10}`$ eventually. Routing alone costs $`O(Q_0^3)`$. This charges no multiple of $s$ for repeated cuts. The physical cost of the initial redesign remains [a separate price](cost.md#size-of-the-redesign). For a claim requiring monotone hardness only just above $`P^8`$, (9) must itself fit that cap or be sharpened.

## Simultaneous limit on the shifted orders

For either shifted order, at the above price, put $`R=1+\sum_{i=0}^{a_*-1}(r_i-1)`$. Then

```math
 m+1\le \min\left\{S,\ 2R+\frac{4PS}{dQ_0}\right\},
 \qquad
 \frac{(m+1)Q_0}{S}\le\frac{2RQ_0}{S}+\frac{4P}{d}. \qquad (10)
```

The proof constructs **one** sequence for all levels. On a slice with current top $z$ request the final cut at $`T_{a_*}(z)`$. Also request the level-zero cut at $`Q_0-1`$ to cover clipped grid positives. For every round $i$ choose the range containing $`T_i(z)`$. For each cell of that range request the level-$i$ cut at its rightmost word with the cell flag as request wire. Finally OR the combined answer with [the hit](packing.md#the-monotone-test-used-at-a-step) for positives losing fewer than $d$ ports.

Each request rejects every negative when active. At the final level this follows from monotonicity, and at level zero from maximality of the target. In a current range no active flag can be strictly before the actual cell of a negative. A negative below the range rejects by position. No negative can be above the current range. Hence save a missed positive, which loses at least $d$ ports and strictly decreases the final label.

Consider a step staying in its top's ranges at **every** round. At each level the true cell flag of the save is one. No earlier cell flag can be one since its right-end comparison would accept. The save is therefore matched through every round. On it, (6) subtracts exactly the current cell start and adds the constant $A$, without clipping. On the grid the save is regular by the endpoint test.

Group the $m+1$ top and saved words into consecutive runs with identical tuples of ranges. Each component is nonincreasing along the sequence, so at most $R$ runs occur. After the first word of any run all saves there match throughout. At each level their actual cells coincide by monotonicity of the label and antitonicity of the first flag. Consequently differences between these saves in final label equal their differences in initial word, by (6) at every round.

If a run has matched saves after entry, write $g$ for the integer length of their span of final labels, including endpoints. Between the first and last such saves the weight loss is less than $`4Pg/Q_0`$ by the same two rounding arguments as in [the single partition proof](packing.md#why-individual-intervals-cannot-absorb-many-saves). The run thus contains at most $`2+4Pg/(dQ_0)`$ words including entry. Use $`g=0`$ for an isolated entry. The spans are disjoint by strict descent of the final label, so their lengths sum to at most $S$. This proves (10). The actual number of runs can replace $R$.

In particular, using ranges of mixed depths with $`S/R\ge Q_0\ell/P`$ still gives at most $`O(P/\ell)`$. If $`m=\Theta(P/\ell)`$ and a growing gain is sought, then $`S=o(Q_0)`$ is necessary, and at least $`(1-o(1))(m+1)/2`$ distinct runs must occur on the constructed path. This leaves open a method changing range often with very narrow cells. The limited budget of the unshifted source does not by itself supply the redesign at eight.

## Replay and limitations

[Offset.lean](Offset.lean) checks monotonicity of the offset, both target inequalities with the range cap, a drop bound, the grid stretch and telescoping from the per-round price. Its six reports use `propext` and `Quot.sound` under Lean 4.19.0 with trust zero. The DAG constructions, interpretations, global trajectory and size rates are hand deductions.

[cells.py](cells.py) covers 729 subdivisions on seven labels, 59,836 target checks, 193,699 ordered pairs of labels and flag states, and 6,270 matched differences. It tests 186,201 two-level targets on five labels under the stated sign conditions. [traverse.py](traverse.py) builds a physical positive DAG for the shift and grid using a two-NOT multiplexer source on five and eight inputs. It tests all five- and eight-port words and every subset of request flags at each depth for (3), including 556 grid cases strictly above the clipping threshold. Across 160,128 evaluations the leaf and swept answers agree even with 24,820 spoiled producer readings, 93,014 first double ones and 34,272 first double zeros. A first version expected a discrepancy between leaf and sweep. Its absence led to the invariant above. These controls do not establish asymptotic hardness.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-guard-packing
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Offset.lean")
python3 -B "$d/cells.py"
python3 -B "$d/traverse.py"
node graph/github_math.cjs "$d/repeat.md"
```
