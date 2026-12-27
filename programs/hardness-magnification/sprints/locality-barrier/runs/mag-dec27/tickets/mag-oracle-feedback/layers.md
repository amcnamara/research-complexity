# A query obstruction at arbitrary sharing depth

**Candidate for locality.** For the [fixed full projections and exact decision](reset.md), $`S\le 2N+o(N)`$ arbitrary binary gates, $d=o(N)$ observed wires and arbitrary one-bit answers, the following class still forces

```math
 \frac Q T \longrightarrow \infty .
 \qquad (12)
```

The conclusion permits $O(B)$ arity, $`O(n/\log n)`$ query nesting and $O(QB)$ query pins. In fact, all three limits may be dropped for this lower bound. We keep $`s=n^2`$, $`t=\lfloor s/32\rfloor`$, $L=N/B$, $T=Lt$ and $`B=\Theta(n^4\log n)`$. All costs count a shared physical gate once. Only injectivity on the product of live projections is used.

## The class

Use the [cut and compressed graph](reset.md#where-the-ordinary-simulation-stops) with separate observation sinks. The following are the additional hypotheses.

* There are $N-o(N)$ owners, called regular here, each with one private raw position, two exits and a Boolean function of its private bit and two incoming kept values. All but $o(N)$ of them have two distinct regular predecessors and two distinct regular successors. There are only $o(N)$ other kept vertices apart from formal answers. Gates on single-exit paths remain included in the destination functions.
* Assign the [bins of raw positions](sampling.md) to ordered layers, a whole bin at a time, and place each regular owner in the layer of its private bit. The two incoming values at each regular owner are determined by strictly earlier raw layers and the formal answers. Apart from $o(N)$ incidences the regular arcs join consecutive layers. The order of the bins can be arbitrary, and a block can be split across layers.

There is no bound on layer width, depth or number of raw ancestors. There is no assumption of independent behavior on different blocks. For example one may use layers connected by two arbitrary permutations, with permutations and signs changing at every step. A gate computing $`(x\oplus u)\land\neg v`$ at every site is allowed, as is $`x\oplus(u\land v)`$. These cost two ordinary gates per update. A long sequence of layers with at most $o(N)$ initial and end positions fits the count, including arbitrary answer-dependent initial states. The theorem concerns the ability of such wiring to support the required observations. It does not assume the updates alone compute those observations correctly.

The supervisor's [branch count](../../reports/2026-12-27-085444-reuse.md#count-the-places-where-information-can-branch) at `9595e720bf8442041afebf4a21374a16e0298b76` accounts for the two exits and one private input at almost every owner if $Q/T$ stays bounded. It does **not** supply the two incoming values or the layout above. The [bounded-ancestry argument](../../reports/2026-12-27-085444-reuse.md#a-reversible-part-closed-under-predecessors) does not cover this class in general.

## A separate counting lemma for switches

We first give the part which needs neither layers nor a special ordering of addresses. Pair some owners as sources of switches. Each paired source sends its only two exits to the two destinations of its switch. A destination uses only its private raw position and the two source values. The source pairs are disjoint from each other and the destination pairs are disjoint from each other. A destination can in turn be a source. With raw bits fixed require the map from a pair to its two destinations to be nonexpanding in Hamming distance. Assume these switches cover $N-o(N)$ distinct private positions at their destinations and there are $v=o(N)$ kept vertices outside the set of paired sources, excluding formal answers. Include all observation sinks among those $v$ vertices.

Vary raw bits only at the destinations. Write $`Y_j`$ for actual values and $`U_j`$ for a second evaluation. At switch destinations evaluate on $U$ at their sources and **zero** private bits. Everywhere else use the actual incoming values and unchanged private bits, so $`U_j=Y_j`$ there. Put $`\delta_j=\mathbf 1_{Y_j\ne U_j}`$. For each switch with sources $a,b$ and destinations $i,j$,

```math
 \delta_i+\delta_j\le\delta_a+\delta_b+x_i+x_j.
 \qquad (13)
```

Indeed first change the source pair, then the two private bits which each affect only one destination. Sum (13). The left side includes every possibly nonzero discrepancy once. The source sum on the right cancels the terms at all paired sources, leaving

```math
 \sum_{j\text{ outside paired sources}}\delta_j \le |x| .
 \qquad (14)
```

Record the true answer string and just the **support** of this last discrepancy vector. Decode the $U$ values in topological order. For a switch use the earlier $U$ values directly. Every ordinary predecessor needed outside a switch is outside the paired sources, since paired sources use both exits inside their switch. Apply the recorded corrections on such predecessors to supply their actual values. Formal answers are known. This computes the true sink values. In particular a boundary value fed back into later switches is accounted for exactly. A comparison against the original all-zero run would allow that value to spread again.

At least $`(1-o(1))L`$ blocks have at least $B/2$ eligible private positions. Use exactly $t$ ones there in each such block and zeros elsewhere. Each local word costs at most $5t+O(n)$ inner gates by the suffix indicators in [the live-word calculation](reset.md#sampling-two-sparse-partners-per-head). To avoid losing a factor from the exceptional blocks, let $T'$ be $t$ times the **actual** number of used blocks. Then $`T'=(1-o(1))T`$. Recovery requires

```math
 T'\log(B/(2t))
 \le Q+\log\sum_{j=0}^{\min(v,T')}\binom vj
 \le Q+T'\log\!\left(e(1+v/T')\right).
 \qquad (15)
```

For example pad each small subset to size $T'$ with an initial segment of $T'$ fresh labels, then bound the binomial coefficient. Since $B/t=N/T\to\infty$ and $v=o(N)$, this gives (12). No assumption about the ordinary computation on the rest of the graph entered the discrepancy budget.

## Excluding all other behaviors on a positive fraction of layers' sites

Suppose $Q/T$ stays bounded along a sequence. In each of the next steps, a linear number on a subsequence leads to contradiction. When using a fixed-radius neighborhood we discard $o(N)$ sites incident with defects or already excluded types, then their regular neighbors as needed. Regular indegree and outdegree are both two, so a fixed number of such expansions costs $o(N)$. We do not traverse an arbitrary exceptional vertex in this expansion.

**Failure of reversibility.** If a regular owner $i$ ignores its private bit at even one pair of predecessor values, fix one such pair. Given a linear number of these owners, keep a linear number with predecessor and target layers lying in disjoint two-layer stages by choosing one parity of the target layer index. Within stages pack vertex-disjoint triples of target and both predecessors. Each vertex belongs to at most three proposed triples, so greedy selection retains a constant fraction. Other layers or bins may pass through unused.

After the earlier layers and formal answers are known, the two predecessors each compute a fixed unary function of their own raw bit. If one is constant, designate its bit as the target with no prescriptions. Otherwise prescribe the two predecessor bits so that the chosen pair is attained and designate $i$'s private bit. A matched target in either case cannot change even its own output. Processing the graph in order proves joint invisibility for all matched targets. The [sequential test](sampling.md#sequential-test) forces $`Q=\Omega(T\log\log n)`$, impossible. This handles both signs of an irreversible control, including when the answer string causes a different choice in every triple.

**Reversible updates.** Write the remaining functions as $`y_i=x_i\oplus f_i(y_a,y_b)`$. If $`f_i`$ ignores one predecessor, that predecessor's private bit can affect the observations only via its other successor. A linear number of such cases gives a linear packing of source and other successor pairs by bounded degree. Record one bit per pair, the other successor output. Its private bit is the free head and the source private bit is the single sparse partner. This is [the slice count](reset.md#sampling-two-sparse-partners-per-head) with just one partner. The ignored incoming argument can be replaced by zero. Thus there are only $o(N)$ cases of a missing dependence.

If an essential $`f_i`$ is affine, both incoming arcs are additive in the sense of [equation (3)](reset.md#where-the-ordinary-simulation-stops). A linear number gives a linear packing of sources with one additive exit and another exit to a distinct owner. The sources are reversible, so [test 2](reset.md#a-change-chosen-before-seeing-any-answers) applies for every setting. Again only $o(N)$ such cases remain.

**Nonlinear updates.** Every other $`f_i`$ is a signed conjunction, possibly with the output complemented. Indeed an essential affine binary function has two ones, and every binary table with two ones is affine. A table with one or three ones has a unique exceptional argument pair. Call its entries the enabling values. For a source $u$ feeding two destinations, inspect the other predecessor of each destination. If these two siblings are distinct, setting both to their respective nonenabling values blocks both exits of $u$. The same holds for a common sibling if both nonenabling values agree.

A linear number of these sources gives disjoint sets consisting of the source and its one or two siblings. Each vertex can be a sibling through at most two outgoing arcs. All members lie in the same layer. Given strictly earlier inputs and answers, reversibility lets us prescribe either sibling value by its private bit. Designate the source private bit as target. Joint invisibility follows by induction. At a changed source both outgoing effects disappear regardless of the destination's private bit. No sibling is another designated source in that layer. Thus the only changed outputs in each layer are the toggled sources themselves. They have no observation exit. This is the [sequential test](sampling.md#sequential-test) with single layers as stages.

**What remains.** Except for $o(N)$ sources, both destinations therefore use a common sibling, with opposite enabling values for the sibling. The sibling itself uses both its exits on these two destinations. For all but $o(N)$ such pairs the same conclusion holds viewed from the sibling, so the two exceptional argument pairs differ in both coordinates. A change of one source with the other fixed can affect at most one destination, because the other source enables exactly one of the two. Changing both costs at most two output changes. These are precisely nonexpanding switches of the kind required for (13). The two exits and two predecessor slots ensure disjointness on each side, counting each pair only once.

We obtain $N-o(N)$ paired sources, as many destinations, and just $o(N)$ other vertices outside the sources. Equation (15) contradicts a bounded ratio. This proves (12). In particular one cannot obtain a bounded ratio by repeating compare-exchange operations with private XORs and arbitrary intermediate answer processing on a vanishing fraction of the wires.

## Why the conditions matter

The order is used exactly when the roles and controlling values in one stage are determined before its bin randomness is drawn. An arbitrary permutation of the table positions can mix many layers in a single bin. Evaluating an earlier layer would then expose some of the later sampling randomness. Also a high compressed indegree permits a reversible function of many predecessors, for which the classification by two enabling values fails. The switch lemma survives any relabeling. The [sparse reachability test](sampling.md#an-alternative-for-arbitrary-address-orders) removes the bin order in a different regime. None of these arguments charges the ordinary implementation of the final truth table of a query. Recording the answers is essential.

The earlier [incidence obstruction](../mag-oracle-incidence/affine.md) permits arbitrary sharing for nearly affine circuits, and the [limited reuse result](../mag-oracle-incidence/reuse.md) limits the total pins carrying reused values. Here one can have a linear number of reused nonlinear gates with arbitrarily long dependencies. This is a conditional extension, leaving the unrestricted simultaneous question open.
