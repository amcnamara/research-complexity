# A constraint even with many rounds of reuse

The two-message bound has an implication for a general Boolean circuit on these pins, even if its crossing producers occur in arbitrary topological order. It is a condition on the internal gates of **every** such implementation. An easy alternative implementation can satisfy it, as shown [below](#a-single-family-with-a-cheap-bypass).

## A causal cost at one producer

Fix any public placement of fan-in-two Boolean gates at the two holders of the map split. Each input pin belongs to its holder. Charge a pin or gate only once when it feeds one or more opposite-side consumers. Fan-out is free. Use an arbitrary topological order. Let $U$ be either holder and $V$ the other, with private inputs $x$ and $y$ respectively. Write $`c_U,c_V`$ for the respective numbers of producers sent across, $`c=c_U+c_V`$. There is a single output at either holder. Put $`\delta=1`$ if $V$ produces the output and zero otherwise.

Restrict to any promised domain $\mathcal D$ of the printed problem containing the relevant hard family for this first speaker. In particular we may take **just** that family. Denote its proved two-message lower bound in bits by $L$, for example the bound from [the order game](order.md) for $`U=P`$ or [the pair test](pairs.md) for $`U=S`$.

For each pin or gate $v$ on side $U$ define $w(v)$ as the least fixed number of bits of a function of $x$ that lets $V$ recover the value of $v$ from

* those bits and $y$, and
* the actual earlier values crossing from $V$ to $U$ in the chosen order.

Require this only on $\mathcal D$. Unlimited work and length-dependent advice are allowed. The functions can be made total arbitrarily elsewhere. The timing matters. A later wire that reveals $v$ is unavailable at this step.

Call a producer stable if its value is determined by $x$ on $\mathcal D$, allowing arbitrary changes in $y$ consistent with that same $x$. Stable producers have $`w(v)\le1`$. A value determined by $y$ alone has $`w(v)=0`$. There is also a structural bound. Cut the incoming crossing wires at the boundary of $U$ and regard each distinct incoming producer as one variable. Let $`d(v)`$ count the variables reaching $v$ along local paths. Then

```math
  w(v)\le 2^{d(v)}.
```

Indeed, tabulate the value as a function of just those incoming bits, fixing $x$. The replier knows the necessary arguments at the stated time. One table per producer suffices however often its output is reused. The ability to compress the tables further is allowed in $w$.

## Every cut has large cost

Keep all vertices on $U$ and only local wires between them. Use any set $T$ of these vertices meeting **every** directed local path from a private input pin to an outgoing crossing producer. A path can have length zero. Let $`W(T)`$ be the minimum length of a **single** summary of $x$ permitting each value in $T$ to be recovered at its own time with the information above. Then

```math
 L \ \le\ c_V+\delta+W(T)
 \ \le\ c_V+\delta+\sum_{v\in T}w(v). \qquad (5)
```

To prove this, first send the joint summary. At $V$ simulate all its own gates together with the portions of $U$ needed for the outgoing values, stopping backward traversal at $T$. No private pin of $U$ is needed beyond that cut. At a stopped vertex use its decoder with exactly the earlier return values. Induction in the global order proves agreement with the actual execution on every legal pair. This remains true for cuts that are not antichains. Finally reply with each $V$ crossing value once and, if needed, the output. The first sender can finish its own computation or read that output. This is precisely a two-message protocol. Separate optimal summaries give the second inequality. There is no charge assumption about building or evaluating the joint summary because the lower bound even permits unlimited local work.

Taking all outgoing producers as $T$ gives a direct numerical test on arbitrary local dependencies. For example,

```math
 c_V+\delta+\sum_{v\ {\rm outgoing\ from}\ U} 2^{d(v)}\ \ge\ L.
```

## Many gates depend on both private inputs

Give each local vertex capacity $w(v)$. Set $`F=\max(0,\lfloor L\rfloor-c_V-\delta)`$. By (5) there are $F$ units of integral path flow from $U$ pins to $U$ outgoing producers. To see this directly, split each vertex into an input and output joined by an arc of that capacity. Give the original arcs and the new source and sink connections capacity $`F+1`$. Any cut of capacity below $F$ would give a forbidden vertex cut. Augment along residual paths by integral units until reaching $F$. If this stops earlier, residual reachability gives just such a cut. Decompose the integral flow into unit paths.

For any integer $`t\ge0`$, at most $`2^t c_U`$ paths end at a producer with $`w(v)\le 2^t`$. The others end at producers with $`d(v)\gt t`$, even allowing optimal local compression with all earlier return values. On each such path stop at its first **nonstable** vertex. There is one because the endpoint has capacity greater than one. The path begins with a stable input pin. All preceding vertices are stable, have capacity at most one and cannot be shared by different paths.

Two paths cannot first lose stability at the same gate. That would require two distinct stable local predecessors at a gate with at most two arguments. Its result would be stable. Every identified gate has positive capacity, so its result cannot be determined by $y$ alone either. In fact there must be two legal runs with the same $y$ and identical earlier return values on which that gate differs. Otherwise its decoder could use the empty summary. Hence at least

```math
       \max(0,F-2^t c_U)
```

**distinct physical gates on this side** change with $y$ at some fixed $x$ and change with $x$ at some fixed $y$, all witnessed on $\mathcal D$. Their stable prefix paths from distinct private pins are disjoint. Each gate has a local route onward to a high-cost crossing value. This last statement is about wires. It does not assert semantic sensitivity along every individual route.

Apply the result to both sides of a single placement. Each can use its own hard subdomain. If $`c=o(N)`$, choosing $`t=0`$ gives at least $`(1/30-o(1))N`$ such gates on the successor side and $`(1/32-o(1))N`$ on the predecessor side. At $`c=O(m\log\log m)`$ take $`t=\lfloor(\log_2\log_2 m)/2\rfloor`$. Then $`2^t c=o(N)`$ still, and the gates lead to outgoing values each depending locally on more than $t$ distinct incoming producers. No off-promise computation can provide a witness needed in this count.

## A single family with a cheap bypass

At width $m$ use the two hard products on $`m-1`$ coordinates and append a zero coordinate. Give it a constant-zero row in both maps on the order product and a unary constant-zero table on the first coordinate on the pair product. This tag is readable locally by either party. No other row uses the tag coordinate. Extend name widths consistently. Mutuality forces the extra bit zero at both ends, preserving exactly the endpoint and the source. The leading constants are unchanged.

On this union **either** fixed two-message direction costs a linear fraction of the printed bits. A central circuit can simply decode the names, compare letters or evaluate the selected tests, with polynomial size. There is also a short interactive implementation with polynomial total gate count.

* On the pair product $P$ sends $i$, then $S$ sends $`X_i`$. The predecessor holder evaluates its tests. A leading dummy can accommodate the opposite starting party. This costs $`O(m)`$ bits.
* On the order product $S$ knows the order and sends it plus its letter at every $`\lceil\sqrt p\rceil`$-th comparison. The predecessor holder can test those samples and send back the index and its own intervening letters for the interval containing the boundary. The successor holder can find the colour. With an optional leading dummy this costs $`O(m\sqrt{\log m})`$ bits. A common output can be added for one more bit.
* With more rounds $S$ sends the order and then uses midpoint equality tests with $P$ at $`O(m\log\log m)`$ total cost. It suffices to maintain one equal and one later unequal position, using the sentinels. On agreement inputs outside a single boundary, any such adjacent change has the forced colour.

For a fixed three-message sequence use padded fields, with the final receiver deciding. If the useful direction starts with the first speaker, the third message can carry its computed bit. Otherwise use the leading dummy. For a single-output circuit the output can be placed at that final receiver. To make the decision at another designated holder costs at most one extra bit. All generation, index routing, equality tests, local state updates and decoding use polynomial-size circuits. Even independent $`O(N^4)`$ scans and multiplexers per field bit and polynomially many padded fields suffice. Each transmitted bit needs only one crossing producer and a constant number of extra gates to fix its placement. The same summary or decoded value may feed every consumer requiring it.

Thus (5) is compatible with polynomial size and a small cut when repeated interaction is allowed. A placement with a small number of crossing producers can perform extensive work using older received values before sending new ones. A transfer excluding such implementations on the full domain would require a further argument.
