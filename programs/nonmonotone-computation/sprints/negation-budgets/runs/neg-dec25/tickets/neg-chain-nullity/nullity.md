# One monotone circuit for adjacent levels of graphic nullity

**Yes.** On the $`n^2`$ ordinary edge bits of a bipartite graph $G$ of side $n\ge1$, let $d$ be the number of edges minus $2n$ plus the number of connected components, counting isolated vertices. Let $P$ denote perfect matching feasibility. For any $a$ in $`0,\ldots,(n-1)^2-1`$, a uniform $`O(n^7)`$ circuit of binary AND and OR gates computes

```math
[d\ge a+2]\ \lor\ ([d\ge a]\land P).
```

This is one circuit agreeing on **both** levels $`a,a+1`$, with the same construction and exponent for every choice. Constants and wires are free, fan-out and depth unrestricted. The circuit is deterministic and specified on every graph. If all levels are wanted simultaneously, copying over $a$ costs $`O(n^9)`$. A single bit required to agree without any level parameter on the union of all pairs would be unrestricted monotone perfect matching, a different statement.

The key is that a skipped edge has a certificate consisting entirely of edges **whose deletion lowers the rank**. The same proof allows $k$ positive auxiliary bits $z$ and rank $`B=d+|z|`$. Put $`C=n^5+(n^2+k)^2`$. All intervals of $w$ consecutive ranks individually cost $`O_w(n^{2(w-1)} C)`$ for fixed $w$. The exponent depends on $w$.

## Fixed signs, including on infeasible inputs

Use the [archived forest-parity argument](https://github.com/amcnamara/research-complexity/blob/bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1/branches/optimal-shared-inversions-for-matching-by-forest-parity.md) and [its gate emitter](https://github.com/amcnamara/research-complexity/blob/bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1/experiments/optimal_shared_inversions_for_matching_by_forest_parity.py). In public row-major order set $`s_e`$ if edge $e$ is present and its ends are connected by earlier present edges. These signals are positive, computable together by incremental reachability in $`O(n^4)`$ gates. The nonskipped present edges form a spanning forest, so $`\sum_e s_e=d`$ and the complete graph gives the maximum $`D=(n-1)^2`$.

We need a positive circuit $`A(x,v)`$, on edges $x$ and auxiliary rails $v$, with

```math
A(x,\neg s(x))=P(x)
```

on **all** graphs. The archived witness has free behavior on no instances. Here is the extra check that makes the equality hold.

1. With correct rails, take the forest $`F_e=x_e\land v_e`$. The archived cycle test gives both signs of cyclicity $`C_e`$. A skipped edge is cyclic. For any forest edge, some skipped chord crosses its fundamental cut exactly when the edge is cyclic. For the negative test require $`v_e`$ and, for every chord candidate, either its negative skip rail or connectivity of its two ends in $F-e$. This also handles absent edges.
2. Use the archived positive messages for odd-degree parity on the forest, including the fixed wiring for absent edges. Start each edge domain at $`(1,F_e)`$ for zero and one. Each endpoint sends the possible values satisfying odd parity with its other incoming messages, respecting the domain. Run $2n$ synchronous rounds. Intersect the two directions on each edge, obtaining $`Y_e^0,Y_e^1`$. Require the positive guard

```math
E=\bigwedge_e(Y_e^0\lor Y_e^1).
```

3. If all components are even, the unique all-odd forest word exists. Each edge value is the parity of the size of one side of its tree cut. Its assignments survive in every message, so absent edges send the neutral zero-only domain. Propagation is exact from the leaves inward and $E=1$. If a component is odd, messages from absent edges are always **subsets** of the neutral domain. By induction, messages on present edges are contained in the messages on the actual tree with absent edges omitted. On either side of a present edge the value required by the tree is the parity of that side's size, even when the two sides disagree. With absent edges omitted, the two side messages stabilize within $2n$ rounds by induction on height. An odd tree with an edge therefore gives an empty intersection. An isolated vertex sends the empty message on each incident slot, since all other slots allow at most zero and the edge itself forbids one. There is at least one slot. Thus $E=0$ for every odd-component failure.
4. On even components feed the two signs $`(C_e\lor Y_e^1,\neg C_e\land Y_e^0)`$ into the archived deterministic matcher with signs propagated through every gate. This describes a subgraph preserving all perfect matchings, because every odd word agrees with any perfect matching on bridges by summing parity on one side. No deleted or absent edge can enter the chosen word. Require a selected edge in every row of the matcher's final partial matching, and AND this test with $E$. The resulting $A$ is positive in its supplied wires. For correct auxiliary signs it is exact, and on yes instances both signs of the incidence word are available. Define the fixed total word $W$ by zeroing all incidence bits when $A=0$ with correct signs. In particular a wiring that leaks arbitrary answers on odd components is not used as a total decision procedure.

Counting all per-edge forest reachability tests costs $`O(n^5)`$. The parity rounds, two signs of the bounded augmenting circuit and guard fit that bound. No negated input is supplied to the final monotone circuit.

## Extending by one rank

Let $`L_{a,b}`$ be zero below $a$, equal to $P$ on ranks $a$ through $b$, and one above $b$. For $a=b$ sort the $`s_e`$ and $`z_i`$ together using binary comparators. On rank $a$ hardwire the complements of the sorted outputs and reverse the comparators. For descending outputs $`u=p\lor q`$ and $`v=p\land q`$, the input complement is $`\neg p=\neg u\lor(q\land\neg v)`$ and symmetrically for $q$. This gives exact negative skip and mask rails at that rank. Use $A$, gate by $`[B\ge a]`$, and OR with $`[B\ge a+1]`$. This takes $O(C)$ gates. The fixed-rank part before gating can give false positives one rank higher.

Now assume a monotone $`L_{a,b}`$ is available. For every possible edge $u$ use one copy with that edge fixed absent,

```math
D_u=L_{a,b}(G-u,z).
```

Run the positive skip circuit with AND and OR swapped and constants exchanged on these $`D_u`$. By De Morgan duality its output vector is $`v=\neg s(\neg D)`$. Both complements here describe semantics. The wiring uses no NOT gates. Set

```math
L_{a,b+1}=[B\ge b+2]\lor\bigl([B\ge a]\land A(x,v)\bigr).
```

* **Yes, $`B\ge a`$.** For each absent edge $u$, deletion leaves the same yes instance, so $`D_u=1`$, even above $b$. Thus $`\neg D\le x`$ and $`v\ge\neg s(x)`$. Monotonicity of $A$ in these wires gives acceptance.
* **No, $`B\le b+1`$.** If $`s_e=1`$, take $e$ and a simple earlier path between its ends. Every edge $u$ in this certificate lies on a cycle. Deleting $u$ preserves component count and lowers $B$ by one. Deletion cannot create a perfect matching. The new rank is at most $b$, so $`D_u=0`$ even if it is below $a$. The whole certificate survives in $`\neg D`$. Consequently $`s(\neg D)\ge s(x)`$ and $`v\le\neg s(x)`$. The same positive circuit now rejects. A bridge or an absent edge on this input need not give a reliable deletion answer.
* The two outer thresholds impose the required values elsewhere.

This pays for $`n^2`$ copies of the shorter interval, one dual reachability computation and $O(C)$ more gates. It proves the bound by induction. The argument extends to any monotone decision with a positive implementation given the complements of positive signals, provided every true signal can be certified by coordinates whose deletion strictly decreases the integer rank. The rank thresholds and single-level signs must also be priced. Mere monotonicity of the rank does not guarantee that support property.

## If the pair is selected at evaluation time

For $D\ge1$ one can even use a single output with a binary **reverse** index $u=D-1-a$ supplied as ordinary positive bits. Take the OR over $`0\le i\lt D`$ of

```math
[u\ge D-1-i]\land L_{i,i+1}.
```

A comparison to a constant is monotone in the bits of $u$. Recursively at a constant zero digit OR the input digit with the remaining comparison, and at a constant one digit AND them. Exactly $`i\ge a`$ are enabled, and these clipped functions decrease pointwise with $i$, giving the requested answer. This uses $`O(n^9)`$ gates with all the pairs. The reverse encoding matters for this stronger parameterized version. The original per-pair result needs no index wires.

## Scope, prior comparison and checks

This is an adaptation of the pseudo-complement argument in [Kardeş, v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10), also stated in [Fathi, v1, Lemma 29](https://zenodo.org/records/25582128). On weight layers deletion of any present coordinate works. Graphic nullity can stay fixed on a deletion. The change here is to dualize exactly the predicates with rank-decreasing certificates after making the forest decision total. The older forest code supplies the necessary restricted representation. Neither tractability of ordinary matching nor the promise-only witness gives the interval lemma by itself. This does not contradict the [monotone matching lower bound](https://arxiv.org/abs/2507.16105). The interval width is fixed.

[Deletion.lean](Deletion.lean) proves the conditional step for an abstract family of signals. `yesBound` and `noBound` prove the two comparison directions and `extend` checks the clipped result. From the repository root run `(cd lean && lean ../programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-nullity/Deletion.lean)`. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound` on the first and last declarations and `propext` and `Quot.sound` on `noBound`. The graph hypotheses, gate realization, complexity and odd-component rejection are hand proofs. The older [forest lemmas](https://github.com/amcnamara/research-complexity/blob/bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1/lean/PositiveForestParityMessages.lean) check local support and tree parity, with no formal claim here about the entire circuit.

Run [nullity.py](nullity.py) from the repository root with

```sh
PYTHONPATH=experiments uv run --no-project --with networkx==3.7 python -B programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-nullity/nullity.py
```

Packed gate evaluation agreed with component merging and direct permutation containment for every graph through side four on every one- and two-level interval, and on every three-level interval through side three. The emitted adjacent netlists used only constants and binary AND and OR. Their largest binary counts at sides two, three and four were 987, 31,945 and 214,952 respectively. The emitted lists were also evaluated through side three. The implementation uses existing matcher gates solely as a structural circuit control.

**Failed shortcut.** Directly reusing the single-rank frozen signs gave 865 false positives among upper-level no instances over the adjacent pairs at side four and none on smaller sides. For example the rows `1111`, `1100`, `1000`, `1000` have eight edges, one component, nullity one and two rows confined to the same column. Freezing at zero accepts that graph. The joint circuit rejects it.
