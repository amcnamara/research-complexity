# A constraint on shared gates in arbitrary order

## Summaries and the two cuts

Consider any circuit and placement in the [physical model](prices.md#pricing-a-physical-implementation), with any number of changes of direction. It need only work on promised inputs of the [new family](prints.md). Write $`c_S,c_P`$ for the numbers of distinct crossing producers on the two sides, and $`c=c_S+c_P`$. We adapt the [earlier paired cut](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/sharing.md#a-cut-involving-both-holders) in the other direction, charging just the crossing values that remain accessible by a path avoiding the cut.

For each vertex $v$, let $d(v)$ count distinct opposite producers with a wire across followed by a local path to $v$. Use paths of length zero as needed. Give $v$ weight $w(v)$ equal to the fewest fixed bits summarizing its own private print so that the opposite holder can recover the value at $v$ from the summary, the opposite print and those $d(v)$ actual values. Require recovery only on the promised pairs. Arbitrary local computation and completions are allowed. The local truth table after substituting the private input gives $`w(v)\le2^{d(v)}`$. Call $v$ stable if its own input alone determines its value on the promise. Then $`w(v)\le1`$. A vertex determined by the opposite print and the specified incoming values has weight zero.

Form a directed network on the original vertices, keeping the local successor wires forward and the local predecessor wires reversed. Draw an arc from a successor crossing producer $u$ to a predecessor crossing producer $v$ if **some cross wire out of** $u$ starts a directed path to $v$ in the original circuit. Such paths may change sides repeatedly. The network has all successor pins as sources and all predecessor pins as destinations.

Take any separating vertex cut $`T_S\cup T_P`$, including possibly pins. Put $`W=\sum_{v\in T_S\cup T_P} w(v)`$. On each side call a producer open if it has a local original path from a private pin avoiding that side's cut, including the endpoints. Count the open **crossing** producers on the predecessor side by $`f_P`$. No open successor crossing can lead by an added arc to an open predecessor crossing. The two avoiding paths would concatenate with the arc to contradict separation.

If the output is at the predecessor holder, let $r$ count the open successor producers whose cross wire starts a path to that output. If it is at the successor holder put $r=1$.

## Three sends from a circuit of unrestricted order

1. The successor holder sends its summaries for $`T_S`$. The predecessor holder now knows every open predecessor crossing value.
2. The predecessor holder sends these $`f_P`$ values and its summaries for $`T_P`$. The successor holder can now evaluate all of its own gates, including whichever original crossing values will be needed.
3. The successor holder sends the $r$ values described above, or its single answer bit if it owns the output. The predecessor holder can decide.

Here is the recovery argument used in all three steps. With the sender's summaries given, the receiver can evaluate an owned target if supplied all open crossings from the sender whose cross wire starts a path to that target. Trace back from it. On landing at a sender vertex across a wire, an open value of this kind is supplied. Otherwise the vertex has no local avoiding path from a sender pin. Work back locally to the cut, using ordinary gate evaluation and stopping at cut vertices. An uncut local predecessor of such an uncut vertex cannot have an avoiding path either. At a stopped vertex the decoder only needs earlier receiver values that reach the stopped vertex, still ancestors of the original target. Recursion decreases the original topological rank. This works for comparable cut vertices and for repeated returns across the partition. In the first step the required set of open incoming values is empty by separation. [Cut.lean](Cut.lean) checks all three uses as determination from equal views.

The [product lower bound](game.md#statement) now implies, for an absolute constant $`\rho\gt0`$ and all sufficiently large $m$,

```math
         (m+W+f_P)(m+r)\ \ge\ \rho mN. \qquad (4)
```

This constrains every paired cut without a sender order on the original circuit. With output on the successor side it already forces $`W+c_P=\Omega(N)`$. With predecessor output, even the count of open successor crossings leading to that output matters. The simulated summary bits are an information cost used to prove (4). They add no physical gate charges to the original circuit.

## Distinct physical gates

Every cut has weight at least

```math
    H=\max\left\{0,\left\lfloor
       \frac{\rho mN}{m+c_S+1}-m-c_P
                         \right\rfloor\right\}.
```

Give each vertex a split arc of capacity $w(v)$ and give all other arcs, including those to a common source and destination, capacity $H+1$. Integral flow of $H$ units exists. Indeed unit augmentations stopping earlier would leave a residual reachable set whose outgoing cut had capacity less than $H$, consisting only of split arcs. Decompose into unit paths after discarding cycles. Each path uses one added arc. Thus it pairs a local successor path to a crossing producer with a local predecessor path to another crossing producer, where the first crossing can lead to the second in the original circuit.

For any nonnegative integer $t$, discard units using either crossing producer with weight at most $`2^t`$ at the added arc. At most $`2^t c`$ units are lost, by the split capacities counted over distinct producers. Each remaining crossing producer must have more than $t$ incoming crossing arguments in its local computation. On each local path from its private pin, mark the first nonstable gate. Such a gate exists because the producer has weight greater than one. Stable prefixes are disjoint by capacity. Two paths on one side cannot have the same first nonstable gate, since it would have two distinct stable parents and fan-in at most two, making it stable. Each marked gate has positive capacity since a unit uses it.

Consequently there are at least $`\max\{0,H-2^t c\}`$ **pairs of distinct gates** with no repetitions on either side. At each such gate, variation is possible with its own print fixed by nonstability. Variation is also possible with the opposite print and the specified incoming arguments fixed by positive weight. Both use actual promised pairs. Paths can merge after the stable prefixes. The continuation between the crossing producers asserts reachability only, without a claim of sensitivity of every intermediate wire.

In particular, if $`c=o(m\sqrt{\log m})`$, taking $t=0$ gives

```math
                     \Omega\!\left(\frac{mN}{m+c}\right)
```

pairs in this direction, because $`(m+c)^2=o(mN)`$. At $`c=O(m\log\log m)`$ this is $`\Omega(N/\log\log m)`$, even taking $`t=\lfloor(\log\log m)/2\rfloor`$. On the full unique domain the [earlier reverse cut](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/sharing.md#matched-gates-forced-by-a-small-cut-in-the-circuit) additionally forces $`\Omega(N)`$ pairs in the predecessor-to-successor direction when $c=o(N)$. The two counts cannot be added as disjoint gate sets.

The central evaluation in [the order comparison](prices.md#removing-the-order-restriction) and the short path horizon give controls on what follows. These cut and gate conclusions coexist with polynomial total size and cheap interaction on the very family used in the proof. They do not decide the size of unrestricted separators on the full domain.
