# What remains when the ordinary answers are removed

Use the [direct experiment (1)–(2)](faithful.md). The constructive budget assumes ordinary polynomial size for native HALF-CLIQUE (HC) at one degree. The obstruction is unconditional for the stated interface. It applies even if every gate, ordinary representation and choice of wires is redesigned for the **particular** uniform subfamily.

## Allowed calls

A signed DAG may assemble any positive signals from the physical rails, including a separate answer bypassing all calls. It can make $J$ ordered calls to ordinary old HC circuits of its choice. Each receives an enable $T$ and two rails $`P_i,Z_i`$ for each old edge. All of these are positive functions of raw rails and earlier replies. Calls can share gates. On actual masked lifts at an enabled call require

```math
 P\subseteq x.
 \qquad (8)
```

For instance AND each $`P_i`$ with the group high test (4), paying $r$ gates per binding above the shared tests. Then (8) holds with the current threshold word also on genuine upper inputs. A primary reply is $`T\land C^+(P,Z)`$, for a positive description giving HC on complementary pairs. A secondary reply, if used, is the similarly gated negative answer, correct there for the complement. No correctness on other pairs is implicit.

Write
```math
 K=\bigwedge_i(P_i\lor Z_i),\qquad
 A=\bigvee_i(P_i\land Z_i).
 \qquad (9)
```
Use **complete** calls, including $K$ in $T$, for the first version. Run the very same circuit a second way, replacing the primary by $`T\land A`$ and the secondary by $T$, recomputing all subsequent wires. Write $F$ for the output of this second computation. Require

```math
 \text{both runs reject every genuine false layout at }q .
 \qquad (10)
```

This is a condition **only at upper no**. In particular no bound on the number of supported words, or even any coherence, is imposed at upper yes. The extra condition on $F$ follows in each of the following models.

* Enabled actual calls on genuine upper no are complementary and satisfy (8) with the upper threshold word. Then both runs agree by induction. Each such query has HC value zero by inclusion. With primary replies only, coherence alone suffices by domination.
* Give the primary circuit an additional accepting term $A$ and, for both outputs, use the complementary De Morgan construction below. On genuine upper no with (8), the replacements are dominated by the actual answers evaluated on the actual calls. Again use induction and positivity. In particular one cannot assume that an unspecified ordinary description rejects clashes.

The price includes all physical input signs used, every guard and all routing. De Morgan duplication gives both signs for an ordinary size $`S_j`$ at cost at most $`2S_j`$ above the supplied signs. For each binding (9) costs at most $`4r`$ binary gates, the masks and enables another $`r+O(1)`$ over any other tests, and the final assembly its full binary size. If the original total size is $S$, the second computation costs at most $`S+O(Jr)`$. Different bindings count even when the descriptions are identical. Fan-out and constants are free.

## A first drop forces one word

Compare the actual accepting computation at a masked lift $L$ to the second computation at any rail vector $`W\ge L`$ with $`F(W)=0`$. There must be a first wire in topological order which is high in the former and low in the latter. All ordinary interconnection gates preserve order. A secondary cannot drop since its answer at $L$ is bounded by its enable. Thus some primary drops, with ordered input pairs, both enables high, and **no clash at** $W$. By completeness the pairs at both inputs then specify the same word, giving

```math
 \mathrm{HC}(P_j(W))=1,\qquad P_j(W)=P_j(L)\subseteq x.
 \qquad (11)
```

Here and below the wires at $W$ come from the second computation. Its at most $J$ words are fixed independently of which lower input succeeds, even for adaptive bindings. This combines the [BAND test on conflicting pairs](https://github.com/amcnamara/research-complexity/blob/876c7027c52d003a1984936c3c4e0ca2482ce41f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-separator/extraction.md#eliminate-the-terminal-calls) with the [first drop in adaptive calls](https://github.com/amcnamara/research-complexity/blob/d7fbba4f05377600d752d57503835c8f288c5f35/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-boundary/calls.md#why-the-price-is-at-least-the-multiplicity). The function here is always the same HC, with the low word and the computation changing together.

Two extensions specify how much of this interface is necessary.

**Unrestricted bindings with a black-box guarantee.** Suppose the implementation must succeed even for an ordinary source padded by genuine tautologies and contradictions. Use the admissible pair

```math
 A\lor (K\land C^+),\qquad K\land(A\lor C^-).
```

These are the two De Morgan outputs of the first expression. On partial rails the formulas displayed are the implemented gates. No completeness guard need be imposed externally. Replace the replies now by $`T\land A`$ and $`T\land K`$. On upper no with (8) the primary replacement is dominated, and the secondary agrees whenever its replacement is high, including on a clash. This proves (10) from genuine rejection. A secondary cannot drop. A primary drop forces no clash at $W$, hence none at $L$, and then $K$ and $`C^+`$ at $L$. This proves (11) unchanged. These few gates cost $`O(r)`$ per call. A guarantee for all ordinary descriptions as opaque calls includes this one. Inspection and deletion of the padding lies outside that guarantee.

**Some missing signs.** With (8) and (10), primary replies alone or secondaries dominated by their replacements, one may instead allow at most $h$ absent pairs (both rails zero) on a firing low primary. Pay $`O(r^2)`$ if enforced by a threshold on the available pairs. Keep the clash replacement. At a drop there is no clash at either input. Filling every low absence with a zero bit preserves acceptance by positivity, so $`P_j(L)`$ itself is a true subword of $x$. Moreover $`P_j(W)`$ contains it with at most $h$ extra edges. The [count below](population.md#what-the-remaining-circuit-must-do) absorbs these extras.

The earlier [test (25)–(26)](https://github.com/amcnamara/research-complexity/blob/7bc0a89a223ed35823f8328540683ca382bbe0e3/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-laws/result.md#the-outstanding-ordinary-size-premise) only spoiled the supplied DAG. Both the complete and bounded-absence cases allow arbitrary redesign subject to the interface. The black-box example identifies a specific robust use of the interface. No statement requires all implementations of HC to be robust in this sense.

## Calling at physical order

The same computation may mix these old calls with calls to native HC on all $N$ physical edges, with (8) interpreted as $`P\subseteq X`$ for the actual physical lift. This costs one AND per position if enforced by masking with the raw positives. For applications using upper containment enforce the same masks there. A fixed permutation of either graph order can be undone on the ports. In every call price replace $r$ by its actual number of positions, bounded by $N$.

For a drop at such a call $`P_j(L)`$ is a true physical subword of $X$. Restore the fixed outside bits, leave the data bits as in that subword, and keep its dummy and reserve values. This only adds edges. The resulting genuine graph is on the fixed layout, so the group high bits give a true old subword of $x$. Use the group high bits of $`P_j(W)`$ for the comparison. With at most $h$ extra physical edges at most $h$ old threshold bits can change. This is exactly the input to the count in (16). The thresholds here are only used for the proof of the count. They need no gates in the second computation.

For a circuit with several **fixed** choices of positions supplying genuine signs, there are consequently two distinct cases. A guarded ordinary predicate on just those raw positions is a genuine read test in the [depth comparison](depth.md), with any number of adaptive reads also allowed as specified there. A binding that uses the signs to present a whole old or physical HC instance can instead have arbitrary depth inside HC and feed later calls, subject to the stated conditions on its input pairs and replacements. A global positive computation of the remaining inputs can itself be too deep for the depth comparison. Its necessary cost is then described only by (16)–(18).
