# An order-free consequence of the four-message bound

## Open crossing producers

Consider any circuit on the [promised family](prints.md), including any circuit correct on the full unique domain. Use the [physical prices](orders.md#fixed-split-and-four-blocks) but allow any order of crossings. The count of distinct crossing producers on each side is $`c_S,c_P`$, with total $c$. A producer may be a private pin or a gate.

Use the [previous information cost](https://github.com/amcnamara/research-complexity/blob/1ff39cd1b007ccddcdf50550a81e758dd24023a6/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-wide-feedback/gates.md#summaries-and-the-two-cuts). For each vertex $v$ let $d(v)$ count the distinct incoming producers on the opposite side whose cross wire followed by a local path reaches $v$. A path may have zero local edges. Let $w(v)$ be the minimum fixed number of bits summarizing the **owning** print so that the opposite holder can reconstruct the value at $v$ given the summary, its own print and the specified incoming values. Exactness is required only on promised pairs, with any common choice of the summary and decoding functions. These functions may use unlimited local work. In particular

```math
                    w(v)\le 2^{d(v)}
```

by sending the local truth table after substituting the owning print. If that print alone determines $v$ on the promise, call the vertex stable. Then $`w(v)\le1`$. If the opposite print and the specified incoming values alone determine it, its weight is zero.

Take a set $T$ of vertices, possibly including pins, and put $`W=\sum_{v\in T}w(v)`$. A crossing producer is **open** if there is a local path from a private pin of its side to the producer avoiding $T$, endpoints included. Write $`u\leadsto v`$ when some cross wire out of $u$ starts a directed path to $v$ in the original circuit. This relation allows any number of later crossings and uses the original circuit even through $T$.

Suppose $T$ blocks every chain

```math
              u\leadsto v\leadsto z \qquad (4)
```

in which all three producers are open and belong respectively to the successor, predecessor and successor sides. Only the three local paths witnessing openness must avoid $T$. This is a weaker demand on a set than blocking every open successor-to-predecessor pair. It permits such a pair whenever the second crossing cannot lead to a third open producer on the successor side.

## A simulation with four messages

Call an open predecessor producer early if no open successor producer leads to it. Call the remaining open predecessor producers late. Let their numbers be $e,l$ respectively, and write $s$ for the number of open successor producers. This classification is fixed by the wiring and $T$.

The recovery rule is as follows. Once a side's summaries have been sent, the other side can determine an owned target if it knows every open crossing from the sending side leading to that target. Trace back from the target. At a cross wire an open producer is supplied. Otherwise the producer has no local path avoiding the cut from a private pin. Follow local dependencies until a cut vertex is reached. Each uncut local predecessor of an uncut vertex in this trace likewise cannot have an avoiding path. At a cut vertex, decoding may require earlier incoming values. They belong to the receiver and remain ancestors of the original target. Induction on the actual topological rank completes the evaluation, including cuts with comparable vertices.

Apply this rule four times.

1. Send the successor summaries. The predecessor holder can determine every early producer.
2. Send the predecessor summaries and the early values. Every open successor producer is now determined at the successor side. Any open predecessor producer leading to one of them must be early, since a late one would complete (4).
3. Send the open successor values. The predecessor holder can now determine all its own gates, including late producers.
4. Send the late values if the successor holds the output, so it can finish. If the predecessor holds the output, send just the answer.

[Returns.lean](Returns.lean) verifies this implication by comparing executions with equal views. It also permits different successor cuts in the first and third steps if corresponding summaries are available. With the same $T$ throughout, its summaries are sent only once. The simulated protocol uses at most $W+e$ bits in its first two fields, $s$ in the third and at most $l+1$ in the fourth. The summaries are simulation costs. The original placement still pays once per physical crossing producer.

By [the lower bound](bound.md#claim), if $`l+1\lt n\log n/2`$ there is an absolute $`\eta\gt0`$ with

```math
                   (m+W+e)(m+s)\ge\eta mN. \qquad (5)
```

For example if $`c=o(m\sqrt{\log m})`$, every such $T$ satisfies

```math
     W\ \ge\ \frac{\eta mN}{m+c_S}-m-c_P
                \ =\ \Omega\!\left(\frac{mN}{m+c}\right).
```

The subtraction is harmless since $`(m+c)^2=o(mN)`$. No order condition on the circuit is used.

## Packing local paths to the three producers

Here is one implication for distinct physical gates. Let $L$ be the minimum weight of a set blocking all chains (4). Take three auxiliary copies of the local wires, one for each position of (4). In each copy split every vertex by an arc of capacity $w(v)$, with unlimited other arcs, including arcs from a common source in that copy to its private pins. A route to a producer includes the split arc of the producer. Use copies only for this counting argument.

Select a maximum multiset of $q$ chains (4) among all crossing producers, with a simultaneous integral routing in **each copy** from its source to the $q$ corresponding producer occurrences. These routings can differ. A maximum exists because each copy has finite capacities on the private pins. We claim $`L\le3q`$.

In each copy keep one such flow, with unit demand per selected occurrence at the outgoing end of its split arc. Find the vertices reachable from the source in the residual graph, with these demands fixed and without any arcs out to a common sink. If another producer end is reachable we can augment to it by one unit, possibly rerouting earlier paths but keeping all old demands. The outgoing boundary of the reachable set consists of saturated split arcs. There is no positive flow coming in across that boundary, since it would give a reverse residual arc out. Thus the sum of boundary capacities is at most the source supply $q$, subtracting any demands inside. Removing the corresponding original vertices blocks every local path to each unreachable producer in this copy.

Unite the three boundary sets on the physical circuit. If a chain were still open, all three of its producer ends would be reachable in their respective copies. Three separate augmentations would enlarge the multiset, contradicting maximality. Hence the union blocks all chains and has weight at most $`3q`$. This argument permits several units to use one high-weight vertex and permits overlap between the copies. It does not assume a disjoint-path theorem for triples.

For any integer $`t\ge0`$, discard chains using at least one of the three designated producers with weight at most $`2^t`$. At most $`2^t(2c_S+c_P)`$ chains are discarded by the split capacities in the three positions. Both successor positions refer to the same physical producers, which is why the bound on discarded **occurrences** has a factor two. Each remaining producer has more than $t$ incoming arguments in its local computation.

Follow each selected local route from its private pin to its first nonstable gate. Such a gate exists because the producer has weight greater than one. Within each copy, stable prefixes are disjoint by their unit capacity. Two paths cannot have the same first nonstable gate in that copy, since it would have two distinct stable parents and fan-in at most two, making it stable. Each designated gate has positive weight since a unit passes through it. Thus the gate varies on promised inputs with its own print fixed, and also varies on promised inputs with the opposite print and the specified incoming values fixed.

The two successor copies may designate the same physical gate. Across different chains this causes at most two conflicts per chain, one per successor position. Greedily retain a chain and delete its conflicts. This retains at least

```math
               \frac13\max\{0,\ L/3-2^t(2c_S+c_P)\}
```

chains with **no designated gate shared by different retained chains**. Each has a predecessor gate and one or two successor gates. No claim of three distinct gates within each chain is needed. Intermediate routes may merge, and $`\leadsto`$ certifies reachability without claiming sensitivity of each wire.

Thus $`c=o(m\sqrt{\log m})`$ forces $`\Omega(mN/(m+c))`$ such chains by taking $t=0$. At $`c=O(m\log\log m)`$ even $`t=\lfloor(\log\log m)/2\rfloor`$ leaves $`\Omega(N/\log\log m)`$ chains. This concerns physical gates feeding a longer pattern of returns than the earlier pair bound. It is consistent with efficient central evaluation and [polynomial size on this same family](orders.md#unrestricted-interaction-and-central-inspection).

## A failed shortcut

Let the successor holder have $x,z$ and the predecessor holder have $y$. Send $x$ across, return $`x\oplus y`$, relay that value back, return it unchanged to the successor, then send its XOR with $z$ to the predecessor. Append a final relay if needed. With $T$ empty the two middle copies of the first return value have no local path from a private pin. Tracking only paths that stay local after the initial crossing misses the path from the first return to the later XOR with $z$. The abbreviated test would permit the third message to require that XOR even though the successor holder has learned nothing about $y$. The full relation detects the chain. [ports.py](ports.py) tests this circuit, a version with reuse, and the three independent routing choices.
