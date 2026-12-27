# A loss per pair below three gates per row

**Unrestricted sharing, arbitrary query feedback.** In the [exact projection model](sampling.md#model) fix $`0\lt\delta\lt1`$. If the ordinary cost is $`S\le(3-\delta)N`$ then

```math
Q=\Omega_\delta(T\log\log n)=\Omega_\delta\!\left(\frac{N\log\log n}{n^2\log n}\right).
\qquad (4)
```

In fact the bound uses only the AND and OR count. The query topology and arities are arbitrary. This improves the $`\Omega_\delta(Ln)`$ scale of the earlier capped subcube calculation in [the monotone-bit ticket, (7)](../mag-charge-monotone/proof.md#a-single-charge-for-the-shared-graph) at `585c9bfd025500feb349bab56011342729926efd`. Full projection gives the required sparse recovery with no selector. The loss in (4) is smaller than $H$ by order $`\log n/\log\log n`$. We give a matching upper bound for the [abstract pair argument](causal.md) with free processing. The actual gate cost is addressed here only by the lower bound.

The main point is that after taking out one incoming wire per matched source, the usual count below two gates per row supplies **pairs**. Removing those wires may create many dead ends. We sample a small number of temporary outputs at the removed wires to keep track of paths into the dead regions. We then force constants at a bounded number of raw inputs per pair. The resulting loss is simultaneous in one physical graph.

## Cut one wire per matched gate

As in [the earlier matching argument](../mag-charge-monotone/oracle.md#a-matching-and-a-common-restriction) at the above pin, disconnect queries as formal sources, push ordinary signs into pins and output labels, and simplify gates with repeated predecessors to signed wires or constants. Every remaining binary gate has distinct predecessors, and either pin can be fixed to force the output. This last fact fails for XOR. A list of $d$ observations is represented by $d$ individual terminal vertices with one incoming wire each. Match raw sources to binary gates taking them as direct inputs. Use a maximum matching of size $M$.

If $`N-M\ge\delta N/4`$, there are at least $`\delta N/4`$ disjoint trees of raw inputs in the following sense. A gate with two raw predecessors contributes one undirected edge, and one with a single raw predecessor contributes a stub. Each component with a stub or cycle matches all vertices by orienting a spanning tree from the stub or a forest from the cycle. A tree with no stub leaves exactly one unmatched, including isolated vertices. Discard at most $d$ components containing directly observed raw sources. In each remaining tree a leaf can be hidden by fixing its neighbor, or the isolated vertex is already invisible. These are disjoint one-control restrictions for every answer string. This gives even (1) of [the sampling proof](sampling.md).

Otherwise remove the **other** incoming wire of each matched gate for graph analysis. Give each removal a separate label, located at the wire's tail, even if several tails coincide. The matched raw source is the controller of this label. A controller occurs at just one matched gate. Denote this graph before any pruning by $G$.

## Tracking unobserved paths

Mark each of the $M$ labels independently with probability $`p=\delta/256`$. Attach a fresh terminal at each marked tail. Let $Z$ count these new terminals and $`D=d+Z`$. For a raw source $i$ let $`R_i`$ be the labels whose tails are reachable from it in $G$, including a zero-length path. This set is defined before marking. For a vertex $v$ define

```math
R_i(v)=\{e\in R_i:\text{ every path from }i\text{ to the tail of }e\text{ visits }v\}.
```

The nonempty sets are laminar. If a tail is dominated by both $v$ and $w$, these vertices occur in a fixed order on paths to that tail by acyclicity. Say $v$ comes first. Any path to $w$ avoiding $v$ would extend to the common tail without $v$, impossible. Thus $`R_i(w)\subseteq R_i(v)`$. Include the empty set to cover the case of a raw input with no terminal and the case where the selected vertex is a new terminal.

For some constant $`K=K(\delta)`$ we may choose the marks so that

* $`Z\le\delta N/32`$, and
* apart from at most $`\delta N/32`$ bad raw sources, **every** member of this laminar family containing all marked labels in $`R_i`$ omits at most $K$ of its labels.

Here is the probability calculation. Write $`m_i=|R_i|`$. There is nothing to show for $`m_i\le K`$. Among members omitting more than $K$ labels, take the maximal ones. Their nonempty parts are disjoint. For a maximal member of size above $`m_i/2`$, necessarily unique if present, the probability all marks lie inside is at most $`(1-p)^K`$. For all smaller members together, account first for no marks at all. In the nonempty event choose any marked label inside the respective member. All labels outside it must be unmarked. Disjointness and a union bound give total bad probability at most

```math
(1-p)^K+(1-p)^{m_i}+m_i p(1-p)^{m_i/2}.
\qquad (5)
```

Choose $K$ large enough for this to be below $`\delta/256`$ uniformly in $`m_i\gt K`$. Expected marks and expected bad sources are each at most $`\delta N/256`$, giving a simultaneous choice, for instance by Markov's inequality.

## A first branching vertex or a terminal

For counting only, prune to ancestors of the $D$ terminals. A raw source with no terminal path is called unused. A used source follows its unique outgoing wires to its first branching vertex or terminal, called its owner. A branching raw input owns itself. Every path to any terminal goes through the owner. This is the single-exit compression used in [Zhang v1, Section 4](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=8).

Let $A$ be the used raw count, $`s'`$ the number of retained vertices originally representing binary gates and $`m'`$ the number of these with one pin removed. Thus $`s'-m'\le S-M`$. Counting wires gives the following upper bound for the number of branching vertices,

```math
2s'-m'+D-(A+s')\le S-M+D-A .
```

Indeed at most $`2s'-m'+D`$ incoming pins remain, and each used raw source and retained gate spends one outgoing wire. The whole outdegree of a branching formal source was left in the surplus, which suffices to count it. The number of distinct owners is consequently at most $`S-M+2D-A`$.

Make an individual unit of each unused source, and pair used inputs with the same owner greedily, never using a source twice. Each pair supplies one unit. Their total number is at least

```math
(N-A)+\frac{A-(S-M+2D-A)}2
=N-\frac{S-M}2-D
\ge 3\delta N/8-D .
\qquad (6)
```

Discard any unit with a bad source. For sufficiently large $n$ at least $`\delta N/4`$ units remain.

For a retained pair take the first common vertex of its two unbranched paths to the owner as the **intercept**. It exists since the owner is common. This vertex is an ordinary gate in $G$, as distinct raw sources cannot merge at a source and each terminal has just one incoming wire. Every path from either source to a terminal contains the intercept. In particular for either source $i$ the set $`R_i(v)`$ for the intercept $v$ contains every reachable marked label. Any path to such a tail extends to its terminal. For an unused singleton take no intercept. No marked label is reachable from it.

Call the labels not dominated by the intercept the escapes of $i$, counting every reachable label as an escape for a singleton. In the original unpruned $G$ these number at most $K$ per retained source by (5). In particular the estimate includes paths to vertices since pruned away.

## Restore all ordinary gates

Take a unit and let $U$ be its one or two sources. Collect the controllers of all its escapes, **omitting controllers in $U$**. At most $`2K`$ other raw inputs must be fixed. Prescribe at each the forcing value on its own matched gate. The prescriptions are consistent even across units whenever they are on the same controller.

With these values fixed, the unit is intercepted by its one common vertex, or has no route to an output for a singleton. This statement is about paths of differing values in the actual ordinary circuit with identical formal answers. In fact consider any path from a source of $U$ to an observation avoiding the intercept, with every vertex differing. Split at the first formerly removed wire. If there is no such wire, the path contradicts the definition of the intercept or unused source. Otherwise the tail of that wire is reached in $G$ without the intercept, so the wire is an escape. An outside controller forces the destination gate, contradicting difference. For an inside controller, **restart at that controller**, following its retained input wire to the same destination gate and then the old suffix. The restart only needs to be a topological path, since what matters is that every destination of a formerly removed wire on the remaining suffix is unforced. The restart avoids the intercept since the controller is raw and the destination already lay on the avoiding path. Each restart strictly reduces the number of removed edges on the path. Eventually either a forced destination or a path in $G$ alone gives the contradiction. This handles even a pair of crossed matched pins.

Now select many units with these prescriptions simultaneously. Use a cheap coloring of the full $n$-bit row addresses by the three symbols $`0,1,*`$ as in [the matching argument](../mag-charge-monotone/oracle.md#satisfying-many-requirements-with-a-cheap-background). A random binary affine hash to a constant number of bits separates the at most $`2K+2`$ distinct positions of any fixed unit and its controls with probability at least half, by a union bound over pairs. Give each hash value an independent uniform symbol. Some coloring realizes the constant prescriptions and stars on all unit sources for at least

```math
\eta N\quad\text{units},\qquad
\eta=\delta\,3^{-(2K+2)}/8 .
```

A successful unit's controls cannot be sources of another successful unit. Interpret stars as zero. The background now costs $`O_\delta(n)`$ inner gates using hardwired hash labels and ordinary parity circuits.

## Making one endpoint fully variable

We need a stronger family than $t$ flips per block. Choose a power of two $h$ with

```math
n^2\lfloor\log n\rfloor/512\le h\le n^2\lfloor\log n\rfloor/256 .
```

Here and below logs are base two. In a block take any affine slice of size $h$ given by an invertible binary affine permutation of its suffix positions followed by fixing the first $`m-\log h`$ permuted bits to zero. **Any word** on this slice can replace the background there. Independently one can toggle any set of at most $t$ positions off the slice. The resulting word occurs in the projection of $Y$.

For the inner witness, ignore the address prefix and hardwire the block number when evaluating its background. The affine permutation and slice test cost $`O(m^2)`$. For the word on the slice, let $w$ be the largest power of two at most $`\lfloor\log n\rfloor`$. Make indicators of all $`h/w`$ high addresses and group those addresses by their **entire** $w$-bit chunk. For each of the at most $`2^w\le n`$ possible $w$-bit chunks, OR all high address indicators having that chunk, at total cost at most $`h/w`$ gates. OR the resulting group signals for the desired output bits, at most $nw$ more gates. Select the requested bit via the low $`\log w`$ address bits. With partial conjunctions and shared literal negations for the high address indicators this costs at most $`3h/w+O(n\log n)`$ in all. This is the lookup principle from [the hour-five report](../../reports/2026-12-27-082444-hour-05.md#make-most-individual-changes-invisible) at `e51036c7313338191ccf580de48195489f2ee0e5`.

For the toggles divide the suffix bits into at most five chunks of at most $`\lfloor\log n\rfloor`$ bits. Make all chunk equality indicators for $`O(n)`$ gates using partial conjunctions. Combining up to five tests per toggle and OR-ing over the toggles costs at most $`5t+1`$ gates. The final Boolean selection between the slice and the modified background takes constantly many gates. Including the background, the cost is at most $`3h/w+5t+O_\delta(n\log n)\le n^2`$ eventually.

If at least $`\eta N/2`$ successful units are singletons, uniform independent slices in the blocks catch at least $`\eta Lh/2`$ such sources in expectation. Some choice attains this number. Vary them arbitrarily and keep everything else fixed. There are no intercepts, so only the answers can distinguish those tables, giving $`Q=\Omega_\delta(H)`$ already.

Otherwise orient each of at least $`\eta N/2`$ successful pairs arbitrarily. Call the first endpoint the head and the second the partner. Choose independent uniform affine slices again. At least $`\eta L/4`$ blocks contain at least $`\eta B/4`$ partners each by counting rows. At any such block, count the partners whose heads lie on their respective slices, wherever those heads are. The expected count is at least $`\eta h/4`$ and the variance is at most the mean. Indeed distinct heads are distinct rows. In one block a uniform invertible affine permutation sends any two different suffixes to uniformly distributed distinct positions, giving nonpositive covariance. Different blocks are independent.

Drop the pairs with both endpoints on slices. Even for two endpoints in the same block their joint inclusion probability is at most $`(h/B)^2`$. Thus the expected drops in a given partner block are at most $`h^2/B=o(h)`$. Chebyshev's inequality for the first count and Markov's for the drops show that each such block retains at least $`\eta h/16`$ partners with probability $`1-o(1)`$. One common slice choice therefore leaves at least $`\eta L/8`$ blocks that good. No union bound over blocks is needed.

Keep just the pairs into these good blocks with head on its slice and partner off its slice. Say their number is $P$. Give all $P$ heads arbitrary independent bits. Independently, in each good block toggle any $t$ surviving partners. Keep the background at every other position, including unused positions inside the slices. All controls still have their prescribed values. All words are in their projections, even when heads and partners coexist in the same block.

Given at most $P$ joint intercept values and the $Q$ answers, all the observations are determined. Otherwise trace a differing observation backwards to a differing source along differing wires. This path would avoid that source's intercept, which the restart argument precludes. Overlaps of the intercepts only improve the count. Recovery gives

```math
2^{P+Q}\ge 2^P\binom{\lceil\eta h/16\rceil}{t}^{\eta L/8},
\qquad
Q\ge \frac{\eta Lt}{8}\log_2\frac{\eta h}{16t}
=\Omega_\delta(T\log\log n).
\qquad (7)
```

Here $`h/t=\Theta(\log n)`$, and the elementary estimate $`\binom{j}{t}\ge(j/t)^t`$ follows by multiplying the successive ratios. This proves (4). The heads use the entire budget of one bit per pair. The additional cost comes from choosing which partners change. Neither outside fixings nor separate ancestor counts have been added.
