# When a hidden address costs a transcript level

**REDESIGN · compare · candidate.** Hiding a pair of symbols on the matched inputs alone costs no level on the proposed test. If the same mixed gates still hide the pair when the query row is blank, the circuit must spend an ordered comparison or use a NOT confined to that row. An explicit circuit on the fixed host realizes exactly one charged step per star. The unrestricted growing-saving question remains open.

Use the [shared-negation brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. The labelled Lift2 split family, order, matching, singleton charge, full closures, zero error and physical cap $P^8$ are unchanged. $P=16v$ is the port count, $s$ counts all gates and $k$ counts the unary NOTs. The test observes mixed binary gates with at least one pure input in the original DAG, including a pure wire meeting an already mixed computation. No extra signal is required of the separator.

## Decision and first failed premise

1. On the [original stable matches](../l3-mixed-cuts/triple.md), at most two symbols remain per center. The [first selector](selector.md#first-circuit-visible-after-a-deletion) hides both even on a product of linearly many pairs. Its NOT inputs stay zero under every deletion below the crossing pins. A wrong query still forces rejection. The first failed inference was that equality on the two diagonal matches would persist after changing the query.
2. The [crossed test](erasure.md#the-two-comparisons) checks that inference on existing gate values. For a clean query row, agreement on both pairs forces $T(P_0)\lt T(N)$ for the actual ordered word of NOT inputs on the positive and the crossed negative. Otherwise a physical OR exposes the difference on the blanks. Across $m$ stages on disjoint stars, $2^k\ge m+1$ even allowing local NOTs. With $q$ pure NOTs at least $m-q$ sign falls are forced. For a monotone front with the stated complete observation and scalar monotone on its outputs, a fixed-level monotone receiver forces all $m$ rises.
3. The [second selector](selector.md#second-circuit-hidden-after-a-deletion) hides both the matched and the blanked choices. It spends exactly $m+1$ transcript values on these tests, using one shared selector for the local conflicts and the remaining rank window. Both designs implement the same total predicate in $O(P^6)$ gates with $`k\le\lceil\log_2 P\rceil-17`$. These are fixed savings. The second design's open word cannot be terminal.
4. [Ordering the same sites](price.md) charges at least $`\log_2(\delta h!)`$ gates to a **simultaneous monotone** threshold circuit hitting $h$ charged steps on a fraction $\delta$ of the orders. The implicit calculation instead charges information per gate according to its distinct earlier NOT settings. A lower bound on emitted threshold wires alone would miss that distinction. Under the three Lift2 premises, the [product restriction](price.md#pricing-row-local-exceptions-against-the-hard-product) separately gives $`k\ge\log_2 P-\log_2\log_2 P+q-O(1)`$ for $k\le\lceil\log_2 P\rceil$.
5. [One additional frozen evaluation](replay.md) recovers **all** center symbols on a common stable restriction using only mixed outputs. The added gates number at most $17s-k$, all positive, with extra room needed at a saturated cap. This second evaluation is a decoder experiment. In particular a falling NOT word on a blanked negative below a positive cannot be counted as a rise on a crossed negative.

## Why the interface matters

If only the final observation vector is tested, supply the **exact group lists** from the first selector. They coincide on both pairs. At the crossing, the group containing the inconsistent internal edge has empty list. A monotone continuation of unlimited size just ORs over all $2^{D/2}$ assignments of the crossing edges, ANDing one list bit from each group. This also separates the entire promise, since any surviving assignment combines into a coherent row. The grouping has $D=\Theta(P)$ crossing incidences. This enumeration costs up to $O(P2^{D/2})$ binary gates. It demonstrates the issue with unrestricted decoding of a monotone vector. With the polynomial rank receiver the very same lists also suffice, and the first implementation's mixed signals expose the blank. The internal observation hypothesis is essential to the rise argument.

**Next decision.** A circuit with $2^k=o(P)$ must expose one of the two differences at all but $o(P)$ steps of every linear disjoint ordering. Test whether comparable mixed records persist on larger regions when the opposing query can also be changed at their boundary. A useful next obstruction would require many disjoint positive-to-negative intervals on the same circuit **after** allowing the two pure-input ORs at each single edge. The first selector already escapes a charge based solely on the two-symbol residual ambiguity. No lower bound here forces the extra equalities in a general implementation.

## Prior work and verification

I compared the pinned [row collisions](../l3-grid-order/rows.md) and [scalar compilation](../l3-grid-order/scalar.md) first, at `e9c4e3a6bb7b548d62e651b4ce9a44e35429b736`. They count ordered cells of the width-seven decision with side information. Polynomial joint range alone permits a fractional gain. Their equations (2), (5) and (6) price the different ways of supplying thresholds. The later [height test](../l3-grid-order/height.md) at `ee1dd1b7326d3e9f296134541460c62a5101cc01` concerns monotone side values along a positive chain. Here one common change to the query tests a physical mixing gate, and the charged intervals come from actual words and required signs. The proof does not attribute the sign bit of an auxiliary scalar to a NOT.

At the first pin see also the [ordered-sign comparison](../../reports/2026-12-28-ordered-signs.md), [decoder on supplied codes](../l3-interfaces/order.md), [Lift2 joint price](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/rank.md) and [interval packing](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-support/rank.md). The earlier packing counts comparable negative-to-positive pairs. Our test forces opposite signs in transcript order from a splice of incomparable inputs. The first-difference argument is classical in inversion complexity. The counting comparison with [monotone sorting](https://cs.brown.edu/people/jsavage/book/pdfs/ModelsOfComputation_Chapter9.pdf#page=23) is given with (4). The program, historical index, public semantic search and local citation graph were checked for monotone continuations, limited negations, sorting and erasures. Coverage is partial. The historical index reported staleness and the November 2026 S2AG computer science snapshot limits citing years to 2020 onward. The 1994 conference record for [negation-limited Boolean networks](https://doi.org/10.1145/195058.195099) had one local citing edge. No priority or independent verification is claimed. Logic3 supplies no premise.

## Replay

From the repository root with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling project, run

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-scalar-decoder
for f in cross selector orders blank; do python3 -B "$d/$f.py" || exit 1; done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
t="$PWD/$d"
for f in Cross Selector Blank; do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$t" "$t/$f.lean") || exit 1
done
pin=e9c4e3a6bb7b548d62e651b4ce9a44e35429b736
for src in l3-mixed-cuts/triple.py l3-window/replay.py l3-grid-order/scalar.py; do
  git show "$pin:$(dirname "$d")/$src" | python3 -B - || exit 1
done
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

[Cross](cross.py) checks 578 binary profiles, 48 local cases and 871 paths. The [selector](selector.py), [order](orders.py) and [blank](blank.py) tests report their scopes in the corresponding proofs. Lean checks the [local fall and order steps](Cross.lean), [rank label and readout arithmetic](Selector.lean) and [frozen replay implications](Blank.lean). The axiom union is `propext`, `Classical.choice` and `Quot.sound`. The full physical inductions, counting arguments, promise embedding and asymptotic prices remain hand proofs.
