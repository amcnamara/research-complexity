# Feedback and shared gates

The [predecessor-first lower bound](lower.md) has two consequences for other models. One fixes the size of the middle field in the opposite direction. The other applies to **arbitrary** placements without a bound on changes of direction.

## The short middle message is necessary

Write $L$ for the proved predecessor-first lower bound, or any smaller integer. With the successor holder first, let $`a,b,c`$ be the respective field widths. Then

```math
                      a+2^b c+1\ge L. \qquad (7)
```

Start instead with a dummy from the predecessor holder. Send the first field and a table of all final responses, one per possible middle field. The predecessor holder can compute its own feedback, look up the actual response and send the output bit back. Arbitrary default responses suffice at unused entries. This is a three-message protocol in the expensive direction. One can also use the [two-message result](https://github.com/amcnamara/research-complexity/blob/20f92a45bda3a1d33e77c70d97682fd66a769936/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-message-cut/decision.md) for a larger constant. For freely delimited messages of worst total length $D$ with feedback of length at most $b$, pad every string by a delimiter and zeros to its maximum length plus one. The same argument gives $`L\le (D+1)(1+2^{b+1})+1`$. The table is only for a lower bound with unpriced local work.

Conversely let the feedback budget be $b$ bits. In [the batch protocol](batch.md#widening-the-intervals) use address width $`w=\lfloor N/(2\cdot2^b)\rfloor+1`$ instead of the optimized width there. With $`b\ge1`$ there are at most $`2^b-1`$ real marks, so both count fields fit in $b$ bits. For $b=0$ send the successor print once. This gives, uniformly for $`0\le b\le\lfloor(\log\log m)/2\rfloor`$ and large $m$,

```math
       D_{\text{successor first}}(b)
             =\Theta(N/2^b).
```

Indeed $`m2^b=O(N/2^b)`$ in this range. In particular total cost $`O(m\sqrt{\log m})`$ requires $`b\ge(\log\log m)/2-O(1)`$ and is achieved with $`(\log\log m)/2+O(1)`$ bits of feedback. The upper circuit charges remain those of the batch proof. For larger feedback another bound [from whole-message restrictions](rounds.md#finishing-with-a-private-output) takes over. In fact, uniformly for $`0\le b\le C m`$ for any fixed constant $C$,

```math
 D_{\text{successor first}}(b)
       =\Theta\left(\max\{N/2^b,\ m\sqrt{\log m}\}\right). \qquad (10)
```

For the upper bound stop increasing the number of marks as soon as $`\lfloor(\log\log m)/2\rfloor`$ count bits suffice. For the lower bound use (7) and take the second field of the restriction argument to have length at most $b$. The cost parameter here bounds feedback **from above**, so the protocol need not spend the full allowance. Even with free boundaries the order in (10) is unchanged. With unrestricted feedback the exact optimal successor-first cost remains open.

## A cut involving both holders

Use a fan-in-two circuit of any size, with arbitrary truth tables, depth and fan-out. Fix any placement of gates, the two sets of private pins being fixed by the print split. Denote the two sides by $P$ and $S$. A **crossing producer** is a pin or physical gate with at least one opposite-side consumer. Count each producer once. Let $`c_P,c_S`$ be those counts, $`c=c_P+c_S`$, and $`\delta=1`$ if the output is at $P$, zero otherwise.

Use the promised pairs of the [new family](ordered.md), or any larger unique domain. For a vertex $v$ on either side, take the distinct incoming crossing values that can reach it along wires local to its side after the crossing. Let $`d(v)`$ be their number. Give $v$ capacity $`w(v)`$, the minimum fixed number of bits summarizing its own private print such that the other holder can recover its value given that summary, the other print and these $`d(v)`$ actual values. All such functions can use unlimited local work and any completion. Decoding is required only on promised pairs. The information in this definition stops at the inputs of the local computation, so ancestors suffice for decoding in topological order. In particular

```math
              w(v)\le2^{d(v)}.
```

The local Boolean table with the private input substituted gives this bound. If $v$ is determined by its own input alone on the promise, call it stable. Then $`w(v)\le1`$. If it is determined by the opposite input and the specified incoming values, $w(v)=0$.

Form a directed network on these same vertices.

* Keep the local $P$ wires forward and reverse the local $S$ wires.
* For every $P$ crossing producer $u$ and $S$ crossing producer $v$, add an arc $`u\to v`$ when some wire from $u$ across to $S$ begins a directed path in the **original** circuit to $v$. Such a path may change sides repeatedly.
* Use the private $P$ pins as sources and the private $S$ pins as destinations. Local paths may have length zero. The added arcs only represent reachability, with no claim of disjointness on the paths they represent.

For any vertex cut $`T_P\cup T_S`$ in this network separating the two pin sets, including cuts through pins, we have

```math
          L\le c+\delta + \sum_{z\in T_P\cup T_S}w(z). \qquad (8)
```

Here is the protocol proving the inequality.

1. The predecessor holder sends all summaries for $`T_P`$. Let $J$ be the set of $P$ crossing producers reachable from a $P$ pin by a local path avoiding $`T_P`$. Mark an $S$ crossing producer if an added arc reaches it from $J$. For each **unmarked** producer, the successor holder can evaluate its original ancestor circuit, stopping at vertices of $`T_P`$. Indeed every wire from $P$ to $S$ in those ancestors must come from outside $J$, so a local backward trace on $P$ cannot meet a private pin before the cut. To decode a stopped vertex we may also require incoming values on $P$. These are still ancestors of that same unmarked producer, strictly earlier in the original order. Induction therefore justifies the simulation without supplying any marked producer as an unexplained value.
2. The successor holder sends all unmarked values together with the summaries for $`T_S`$. Every local path from an $S$ pin to a marked producer meets $`T_S`$. Otherwise its reverse would finish an uncut network path. The predecessor holder now evaluates all of its own computation. An unmarked incoming value is supplied directly. To obtain a marked one, trace its local computation back to the cut and use the decoders there. Earlier $P$ values needed for this are available by the same induction. Both arguments work for cuts containing comparable vertices.
3. If $P$ holds the output, send it. Otherwise send all $P$ crossing values and the successor holder can finish. Thus at most $`c+\delta`$ bits in addition to the summaries suffice. Joint summaries on each side could only reduce the displayed upper price.

For comparison the [earlier one-sided cut](https://github.com/amcnamara/research-complexity/blob/20f92a45bda3a1d33e77c70d97682fd66a769936/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-message-cut/gates.md#every-cut-has-large-cost) charged the local paths to **all** outgoing producers on one side at a time. Here even an arbitrary combination of the two cuts must pay if together they block every indicated return from $S$ to $P$.

## Matched gates forced by a small cut in the circuit

Put $`F=\max(0,L-c-\delta)`$. Inequality (8) gives $F$ integral units of flow. Split each vertex by an arc with capacity $`w(v)`$, adding a common source and destination and assigning other arcs capacity $`F+1`$. Augment by units along residual paths. If this stops below $F$, residual reachability gives a cut of smaller capacity using only split arcs, contradicting (8). Decompose the flow into unit paths.

Each unit pairs a local path from a $P$ pin to a crossing producer $u$ with a local path from an $S$ pin to a crossing producer $v$. The added arc certifies that the crossing at $u$ can reach $v$. For any integer $`t\ge0`$, at most $`2^t c`$ units have either of their two producers of capacity at most $`2^t`$. On each remaining unit both producers have more than $t$ local incoming crossing arguments. Starting from each private pin on that unit, stop at the first nonstable gate. Such a gate exists since the producer has capacity greater than one.

The stable prefixes on each side are disjoint by the unit upper capacity there. Two units cannot first lose stability at the same gate on that side. It would have two distinct stable predecessors, making it stable by fan-in two. Every identified gate has positive capacity. Thus its value varies on some promised pair of runs with its own private print fixed, and on another pair with the opposite print and the specified incoming arguments fixed. Both variations concern actual gate values, with no off-promise witnesses.

Consequently there are at least

```math
                \max\{0,F-2^t c\}
```

**pairs** of distinct gates, with no gate repeated on either side. Within each pair the two local routes lead to crossing producers linked by a directed continuation from the first crossing to the second. For $`c=o(N)`$ take $t=0$ to force linearly many such pairs. For $`c=O(m\sqrt{\log m})`$ even $`t=\lfloor(\log\log m)/4\rfloor`$ retains this conclusion. After the stable prefixes the routes may merge freely. We count neither the merged routes nor the added reachability arcs as physical gates. No claim is made that every wire on those routes is individually sensitive.

The hard examples have a short horizon and hence admit the polynomial-size successor-first implementation with sublinear crossings. They satisfy these necessary conditions despite easy central evaluation. Extending (8) to an excessive size bound would require a further restriction on how the paired computations can merge.
