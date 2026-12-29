# Alternation on the positive residual

**PREFIX · circuit · candidate.** Two interfaces for converting the [joint local tests](components.md) to a full decision already require $`\ell-O(1)`$ NOTs, even restricted to promised positives in $Z$, with arbitrary shared producers, any gate cap and every sufficiently large order. The argument is structural and does not use lower-bound lifting. The [routing circuit](routing.md) at `f5e0112236d8cbdc2f7f5197730d023900ad0ab1` used one fixed value $r$. Here we test removing that condition.

1. Return the exact bit **some reference covers all marked groups**, using any nonempty dictionary of $`2^{o(P)}`$ fixed reference vectors. A reference covers when $a(x)=q(x)$ in the routing test for it. The output is the existential bit. An implementation need not reveal the index, its scoring method or the lists. We use the same set of charged bundles $E$ as in the [product application](routing.md#how-much-freedom-is-left-in-the-placement).
2. Even with references chosen afresh, return one common compatible assignment on the marked groups. Just returning its bits on the active core edges suffices for the obstruction. This statement uses ordinary one-bit values in a fixed orientation per edge, even without their complements. Here the marked groups, active edges and the count $a$ stay fixed.

Neither signal is required of a decision-only circuit. These are tests of the scope of compression through local information. Every paid bit below is a physical NOT input in topological order.

## A common arrangement

Use the [residual stem](residual.md) and [remaining giant](scores.md#independent-structural-changes-on-the-fixed-core) of $`n_0=\Theta(P)`$ core cycles connected by links of a spanning tree. All guest permissions can be set to just one coherent tuple per socket, all unused incidences to zero. There are no probe deletions, and unused probe branches can be omitted. The forced stem, guest and other unused groups have singleton filtered boundary projections. In the guest this follows from the forced odd vector at the chosen owner and propagation along each link. Thus only the giant is marked. All core vertices are singleton groups. Every active-edge component called large here is too big for any catalogue set.

Each cycle has a chord by the [ordered core construction](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#complete-to-the-prescribed-order-and-fix-the-charge). In the giant allow independently all cycle and spanning links and one selected chord per cycle, keeping other coordinates zero. Modifications below are just smaller affine lists on these coordinates. Every common assignment in the giant extends to a physical row. In each case local witnesses for $`F_+`$ use such an assignment and break the separate stem, and $`F_-`$ still fails at the source. The actual charge and all other parts of the graph stay unchanged.

For comparable inputs, equality of the NOT-input words implies monotonicity of **every** circuit wire on that pair, by fixing the earlier NOT outputs. Also the word itself decreases weakly under deletion by first difference. Thus each step on a descending input chain where any required bit must rise consumes at least one unit of the word integer. This is the usual multi-output decrease argument, here applied only on $`U\cap Z`$.

## Any fixed dictionary

Within each cycle $i$, designate a chord $`l_i`$ and one incident cycle edge $`s_i`$ at its first endpoint. The chord is in $E$, the cycle edge is outside $E$. For dictionary member $d$ form

```math
 c_i(d)=d_{l_i}+d_{s_i}\pmod 2.
```

Start with the distinct vectors $c(d)$ of length $`n_0`$. As long as two vectors remain, take a coordinate on which they differ, retain a nonempty smaller side of the split and remember that bit. At most $`\lfloor\log_2 |\mathcal D|\rfloor`$ coordinates suffice to leave a single vector $`c^*`$ for dictionary $`\mathcal D`$. They are distinct, since a fixed coordinate cannot split again. Choose one attaining reference $`d^*`$.

Permanently impose the remembered parity of $`(l_i,s_i)`$ at the designated endpoint of each of those coordinates. Both projections remain full. In fact each pair belongs to its own cycle, the constraints are jointly satisfiable, the entire giant stays active and all filtered lists there equal their imposed lists. Only references with vector $`c^*`$ can cover the marked groups. At least $`d^*`$ does, since the free cycle and connecting links admit arbitrary reference bits and all other fixed incidences in the giant are in $E$.

Process every other cycle once, in any order, as follows.

* Require parity $`1-c_i^*`$ on its pair. Both projections are still full. Now no reference covers. A reference disagreeing with the selector parities was already excluded, and every other reference disagrees here.
* Fix the cycle bit to $`d^*_{s_i}`$ and the chord to $`1-d^*_{l_i}`$ at both ends. This is a further deletion preserving the new parity. The cycle edge still has its required default. The fixed chord is now exempt because it is inactive in $E$. The reference $`d^*`$ covers again.

Only one cycle edge per processed cycle is lost, preserving connectedness and all marks. At every intermediate input the simple choices of these edge bits extend independently and projections match. In particular the disagreement is a failure of the **reference interface**, never of positive feasibility. The exact existential bit has to rise at least once per processed cycle. Consequently

```math
 2^k\ge 1+n_0-\lfloor\log_2|\mathcal D|\rfloor.                 \qquad (9)
```

Even a fixed exponential dictionary with $`\log_2|\mathcal D|\le(1-\epsilon)n_0`$ has the same obstruction for constant $`\epsilon\gt0`$. The same proof works with all bundles charged. On that version a newly frozen cycle edge is exempt as well. No monotone or computational hypothesis on the method of selecting among the references is needed.

## Even when the assignment can adapt

Use the same cycles. In each take the selected chord and one arc between its endpoints as a closed loop. Let $u$ be its initial endpoint. Choose the complementary arc to have at least two edges, possible since the chord is nonadjacent. Let $A$ be its edge at $u$, $B$ the next edge along it, and $l,r$ the two loop edges incident to $u$. Require equality of the two loop edges at every other loop vertex. Any other incident live coordinate is free. At the junction of $A,B$ require $A+B=1$. Initially allow all three bits $A,l,r$ at $u$. Across cycles these choices are disjoint.

At a chosen cycle impose one extra affine equation at $u$,

```math
 A+l+r=t,\qquad t\in\{0,1\}.
```

Along the rest of the loop $l=r$, so this forces $A=t$ and $B=1-t$ in every common assignment. Either choice is feasible. Locally all individual projections remain full, including those at $u$, so the greatest filtered system is unchanged except at the edited group. No bundle becomes inactive. Throughout this experiment $a$ is constant and $T$ loses exactly one dimension per edit. The assignment need only be correct on these active edges.

For a given circuit choose $t$ to reverse the value it currently returns on $A$ at the next untouched cycle. The required output on **one** of $A,B$ must rise under this deletion, as their values are opposite. Proceed until all $`n_0`$ cycles have been processed. This is a single descending positive chain for that circuit and gives $`2^k\ge 1+n_0`$. If a fixed complementary coding is used for some edge outputs, choose the junction parity in advance so the two **reported** bits are opposite, and use that parity throughout instead. An alternative representation that does not expose these bits need not meet this lower bound.

The second argument does not assume bounded dictionary size. The first requires exact reporting on disagreement even if another local method could solve the same instance. A circuit computing only the decision, an incomplete reference test, or an assignment available only through further charged negations remains outside the corresponding obstruction.
