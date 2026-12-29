# Independent check of the two-input construction

**Confirmed for `promise`.** The [construction in two.md](https://github.com/amcnamara/research-complexity/blob/b986bfa61e7b6d0555982b68efde59e1a41b0185/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/two.md) preserves every answer with its orientation and label. It needs at most two named inputs per output, linear vertex width and a fixed projection to decode. This verdict covers only that claim of `bit-agreement` at `b986bfa61e7b6d0555982b68efde59e1a41b0185`. It excludes the separate path modifications, later work and claims of priority.

I previously checked the baseline model and [the first stage](https://github.com/amcnamara/research-complexity/blob/b986bfa61e7b6d0555982b68efde59e1a41b0185/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/traces.md), including its planned move to locality two. I had seen parts of the Exact-EOL literature. I froze my failure tests before seeing this second-stage proof. The principal risks were a hidden third input to a table, a reciprocal edge involving corrupt data, and two copies of the same hub with different source markers.

## Where the constant depth comes from

Let $`r=n+|S|+|P|+|L|`$ count inputs and gates of the explicitly wired acyclic fan-in-two circuits. Assume $`n\ge1`$ and $`P(0)=0,\ S(0)\ne0,\ P(S(0))=0`$. In the first stage use the **flagged** relation before adding any guard triples. In particular a hub with neither port remains isolated in this relation, even when both proposals default to self.

The two full computations of the compositions need only an extra copy of each map. Include the two mutuality flags, the zero test and $`\ell(x)=L(x)\land[x\ne0]`$. A trace has $`h=O(r)`$ wires and depth $`D=O(r)`$. There are two registers, one clock of $D+1$ bits and a tag. For each original mutual edge the left register holds the departing trace while the right one fills, then the right register holds the arriving trace while the left one empties. The tag distinguishes the two full positions at the turn. The full side fixes the edge even with an empty opposite prefix. Within a prefix the exposed inputs are specified and every exposed gate is forced by lower layers. All omitted wires in these first-stage registers must be zero. These tests suffice by induction, even for unused gates. The next and previous moves are inverse along every such path. A loop gives a cycle.

Check each wire separately. A data update needs only the two tag bits, clock ends and local neighbouring clock bits, a port flag, the corresponding register positions and at most two parents or one designated opposite output. Input occurrence is unrestricted. The hub zero flag uses the stored zero test and the tag. After translating the known hub to zero this gives width $`w=O(r)`$, valid words $V$, maps $f,g$, flags $O,I,Z$ and $`q=O(r)`$ individual failures. At zero the flags are $`(1,0,1)`$. Compile each rule separately to a bounded fan-in-two circuit. Together they have $`p=O(r)`$ wires and **constant** depth $d$. No output computes the conjunction of all the tests.

## Edge classification on unrestricted words

For the second stage write $`C(u)=\tau(u)\oplus\tau(0)`$ for the shifted local circuit trace. For each gate undo the two parent offsets in its truth table and XOR its output offset back in. The resulting table takes zero to zero. A prefix has physical coordinates only for its retained layers. The distinguished word before the final translation is $U$. Call the base slot $B$ and its marker $z$.

1. **Eliminate corrupt words.** For failure bits $b,c$ on the two ends, a guard triple $`(a,u,v)`$ can return exactly when $`a=c,\ u=b\land\neg u,\ v=a\land\neg v`$. These equations force all five bits to zero, which also suffices. Thus on a mutual pair both words pass every test and have zero triples. At most one slot is active per word, with every inactive data bit zero. If no slot is active the word is blank. Both maps fix blank because the shifted gates preserve zero and input regeneration is gated by the old activity. Only the blank loop uses that word.

2. **Account for both ways into the base.** For a pair $`X\to Y`$, let $u,e$ be the source-slot and last return-slot activities in $X$, and $b,i,z$ the base activity, actual incoming flag and marker in $Y$. The equations give

```math
u\land e=0,\qquad b=u\lor e,\qquad z=u,\qquad e=b\land i.
```

Thus an active arrival has either $`(u,e,i,z)=(1,0,0,1)`$ or $`(0,1,1,0)`$. In the first case the base's data writer reads the inactive return slot and supplies the zero trace. In the second case, once the trace is verified, the incoming port excludes the distinguished word. A base departure requires activity in the first forward slot, an outgoing flag, and a backward marker equal to the actual $Z$ stored on that forward slot. This last equation supplies the direction missing from the one-sided marker test.

3. **Force the trace data.** All other slot activities shift along the ring of length $`2d+5`$ consisting of the base and the forward and return slots. Across adjacent forward slots the full inputs agree by copying. In both registers a gate reads parents in the opposite word at strictly lower depth. Induct simultaneously on depth at the two ends. The full traces must be exact. Now every present secondary input equals the specified bit of $f$ on this full input. Repeat the induction for the prefixes. A layer present on just one side has all parents on the other side since the lengths differ by at most one. The empty prefix has no free coordinates. Across return slots exchange the roles and use $g$. This also handles the base boundaries using their shared full side.

4. **Check the middle without circularity.** Forward copying fixes equality of the left inputs across the turn. Backward copying fixes equality of the right inputs. Both pairs of full traces are therefore exact before using any regenerated inputs. Regeneration now forces $`v=f(u)`$ and $`u=g(v)`$ for the two interface words. The individual failure tests and port tests require $`u,v\in V`$, $`O(u)=I(v)=1`$. The same tests on a single full side determine a genuine interface edge away from the turn.

Conversely, each flagged edge determines all its slots uniquely. Direct substitution gives both proposals on every adjacent pair. Nonparticipating registers stay zero, including when a regenerated bit has nonzero offset. The full input, side and prefix length distinguish all incident interior words. The only additional pairs are the blank loop and $`U\to B(0)`$ with marker one. In particular $`B(0)`$ now has both directions. Every other incident base word has marker zero and exactly its original port flags. These classifications apply to all components.

## Source, projection and printed cost

The backward proposal fixes $U$ as a full vector. Its forward proposal has only the base activity and marker set, and the backward proposal there returns $U$ since $`I(0)=0`$ and the trace is zero. Move the base input position for $`\ell`$ first and the $n$ original input positions next. Conjugate by the correspondingly permuted $U$ mask. This sends the new source to zero with all three source equations intact. The first hub translation left the original input and label positions unchanged because they were zero at that hub. Shifting the second trace leaves its input layer unchanged. Finally the $U$ mask touches none of these positions.

Consequently evaluating the two traces and filling the base with zero marker and guard bits encodes each nonzero answer in polynomial time. The first bit equals $L(x)$ even if $`L(0)=1`$. Bits $`2,\ldots,n+1`$ recover $x$ without correction. Uniqueness of the incident words gives the inverse in the other direction. This preserves sources, sinks and mixed labels exactly.

Each slot is a fixed destination. Each register coordinate has a single writer. An ordinary gate reads two old parents, and a regenerated input reads one old activity and one old output wire with the constant offset folded into its table. Activity and marker updates are unary or binary. Each forbidden event uses at most two old bits and supplies one triple output directly. The other two outputs use only old triple bits. No result of a simultaneous update is read by another update. Permutations and fixed bit flips preserve these bounds on the entire cube.

There are $`b=2d+6`$ slots, with at most $`2p+1`$ data bits each. The guard count is bounded by $`\binom b2+b(2p+1)+b(q+1)+1`$. The slot count depends only on the constant local depth $d$, so the total width is $`m=O(r)`$. Print two names and four table bits per output, repeating a name if needed. The two maps cost $`2m(2\lceil\log_2(m+1)\rceil+4)`$ bits plus a logarithmic header, hence $`O(r\log(r+1))`$ bits in total. All layer lists, masks, names and rows come from deterministic polynomial-time scans and constant-size truth tables. No promise test, path search or advice is needed.

## Independent verification

[Raw pair replay](raw_pairs.py) writes and rereads the final binary tables. It evaluates both proposals for each listed edge, including the three source conditions. Z3 4.15.4 checks for a mutual pair on unrestricted words with a tail outside the list. This suffices since the successor is a function. The query assumes no guard, activity or trace validity. The first fixture uses both stages with $`S=1,P=0,L=1`$, repeated pins and an unused gate. The other two use small flagged interfaces directly.

| Fixture | Vertex bits | Printed bits | Mutual edges | Answers | Extra pair |
|---|---:|---:|---:|---:|---|
| Composed one-bit edge | 11,666 | 746,651 | 135 | 1 | None |
| Disconnected, mixed labels | 739 | 35,491 | 20 | 3 | None |
| Loop and isolated hub | 522 | 25,075 | 16 | 1 | None |

**Adverse control.** Set just the backward marker row to constant zero in the first fixture. The marked base over interface zero still receives the source edge but loses its departure. The unmarked twin now launches and has no predecessor. Direct evaluation verifies an extra blue sink and source on a red instance. This isolates why checking only asserted markers is insufficient.

[Diagram.lean](Diagram.lean) checks the boundary equations and the two subdivisions with maximum prefix lengths $D+1$ and $d+1$. The first uses the flagged relation. Only the second adds a root and a blank loop. The theorem `composed` derives orientation and coverage from exact edge images injective on incident vertices. The theorem `readback` proves the inverse on raw answers given the projection and label equations. The physical edge classification, layout and costs are hand proofs above. The boundary checks use no axioms. The remaining printed axioms are confined to `propext`, `Classical.choice` and `Quot.sound`. The pinned `Pairs.lean` and `census.py` also replayed successfully. They cover local lemmas and restricted finite cases.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-two
python3 -B "$ticket/raw_pairs.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Diagram.lean")
```

The pin credits Lee's slot and guard construction. The check uses no external theorem as a premise. Priority is open. A proposed transfer from another problem must still give a correct label on every answer, including those away from the distinguished path. This comparison alone gives no separator lower bound.
