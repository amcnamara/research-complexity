# A sufficient condition using a balanced cut

[Promise obligation](../../../../../../OBLIGATIONS.md) · [Tests](check_cut.py) · [General obstruction](bits.md)

**Claim.** There is a uniform polynomial printed-length reduction from three agreeing answers to one at target locality two on any family with the following resources. A uniform polynomial-time procedure on the input description prints circuits for a region $A$ and for two directions of a bijection on the **actual mutual** edges crossing its boundary. The family guarantees

* $`s=0^m\in A`$ and at least one genuine endpoint is outside $A$,
* the bijection matches every exit $`x\to y`$ ($`x\in A,y\notin A`$) with one entry $`u\to v`$ ($`u\notin A,v\in A`$), with the two circuits inverse on their domains.

Each crossing edge is named by two $m$-bit vertices. There is no requirement on the circuit answers elsewhere. These are hypotheses on the family and the construction. The transformation need not recognize them, receive a list of crossings or be told which endpoint is outside. There can be exponentially many crossings. For example, an involution on ordered edges interchanging the two crossing sets supplies both directions.

## Construction and proof

Retain all mutual edges inside $A$. Replace each paired exit and entry by $`x\to v`$ in $A$. Drop all exterior vertices' old edges. At each free port propose self. In circuits evaluate forward as follows, using the original mutuality tests.

1. If the current vertex is outside or has no mutual outgoing edge, return it.
2. If the edge stays inside, keep it.
3. On an exit, use the paired entry's head.

Backward use incoming mutuality and on an entry use the paired exit's tail. These evaluations do not require computing proposals recursively. The hypotheses ensure every retained or newly assigned port is reciprocal. In particular different exits use different entries. A splice may itself be a loop. Every internal vertex keeps the presence of each port before the self defaults. A vertex with neither port becomes a loop, one with exactly one port cannot acquire another via self, and all exterior vertices become loops. Raw nonmutual proposals play no role.

In any such finite graph the numbers of sources and sinks agree, by summing incoming and outgoing degrees. With three other endpoints there are two sources and two sinks including $s$ among the sources. In the new graph all endpoints are exactly the old ones inside $A$, with orientations intact. This is a nonempty balanced set strictly smaller than four. Hence it consists of $s$ and one old sink. The initial backward proposal is self and the forward port exists and cannot return to $s$, which had no incoming port. This proves all three source equations and both colour cases. The surviving sink need not have been reachable from $s$.

Let $r$ include $m$, a binary gate implementation of the two input maps, and the sizes of the membership and both partner circuits. The new pair costs $O(r)$ gates. It uses constantly many calls, including the two old evaluations for each incidence test, membership at the two ends, selection and one indicated partner. Pad to a joint ordered array with the two output vectors last. By [the ordered circuit projection](../bit-map-cost/transfer.md) at `487445313c539bb2e769e060594e1c6f533e2ac6`, we get $K=2$ and $`O(r\log(r+1))`$ printed bits with the exact answers preserved. Polynomial running time includes generating the circuits, all names and both tables. Even without the projection, the splice is an explicit circuit transformation.

## Formal coverage

[Cut.lean](Cut.lean) implements both proposal rules for arbitrary finite vertex types. An exit is indexed by the inside tail and an entry by the inside head. Those names determine the whole mutual edge. The two hypotheses on the supplied functions in `Cut` are exactly coverage and inverse consistency on these domains. The file proves reciprocity on retained ports, the source equations, characterization of all endpoints and that deleting the source from the resulting endpoint set leaves cardinality one. The balance proof uses the incidence bijection from [the multiplicity count](../bit-multiplicity/Multiplicity.lean) at `f746d64c662297dab05abf44cc17dbcdb4a3ecfd`. The six printed axiom lists on Lean 4.19 are `propext`, `Classical.choice` and `Quot.sound`. Colour inheritance, availability of the matching circuits and the size and locality claims are outside the formal proof.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-to-one
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Cut.lean")
```

## What this hypothesis costs

[Pairing endpoints directly](../bit-agreement/paths.md) at the same revision would need to send one sink to the extra source and invert that choice at the source. Pairing the ends of a short detached path is sufficient there. Here all paired edges may be strictly internal on paths of arbitrary length or on cycles. The hypotheses concern the cut and both directions of a matching, even if the counts of crossings are known to balance. Existence of a set-theoretic bijection does not pay for those circuits.

A supplied extra source is already an $m$-bit certificate whose first bit solves the promised decision. The same holds for either supplied sink. Given a candidate, four evaluations suffice to check its endpoint type and the bit can be copied into the two-bit single-edge control $`00\to01`$ or $`00\to10`$. No such choice is supplied here. A procedure that obtains any such vertex from every exact-three input pays its own entire preprocessing cost. For example, as a total bit procedure with a default on failed checks it would give one accepting name on every control and every promised input, so the [linear bit bound](bits.md) applies.

There is a separate limit on generating the cut itself. In the whole-pointer model, suppose on **all** exact-three graphs one spent $p$ reads to set up such a cut, then $a$ per membership test and $c$ per partner call. A raw proposal in the construction costs at most $2+2a+c$ reads. Therefore [equation (2)](exchange.md#consequence-for-three-to-one) forces

```math
4\bigl(p+4(2+2a+c)\bigr)\ \ge\ n+1.
```

The sufficient condition cannot be inferred in general from a few local queries. A full read of the explicit wiring is still available in the original question.

## Tests that distinguish the hypotheses

**Switched long paths.** Use the first two rows of [the lane construction](../bit-multiplicity/neighbourhoods.md) at `f746d64c662297dab05abf44cc17dbcdb4a3ecfd`. For depth $j$, each path consists of two halves of $`5\cdot2^j-3`$ vertices each at locality nine. Left lanes zero and one start at $s$ and the extra source. The two right lanes end at sinks. The joining permutation is the identity or the transposition. Take $A$ to be lane zero, which includes the designated source and excludes the extra source. In the identity case there are no crossings. In the switched case the two joins are the entire boundary. To find the partner of a crossing, toggle the low lane bit in both names, keeping the word, half and checks. On the new left tail put colour zero for lane zero and the old right head's colour for lane one. Keep the right colour. This involution uses neither the bit as advice nor the names of any endpoint. It restores the lane-zero path in both cases. In the switched case the answer is the sink that had ended the detached path. Thus the construction tolerates exchanging the sinks without certifying which was reachable.

These examples expose the colour in their tables and supply no time lower bound. One can add exponentially many crossings by prefixing a separate component flag after the colour, preserving the old component at flag zero. At flag one make both proposals flip just the low lane bit. Each pair is a cycle. Exactly those between lanes zero and one cross, with the reverse edge as partner. Membership still means lane zero. Each new output reads at most the old nine arguments, its own position and the flag, so locality at most eleven suffices. The number of new crossing edges is $`2^{m-1}`$ for old width $m$, and the partner circuit still has linear size.

**Absent or duplicated links.** Use three-bit vertices with edges $`0\to1\to4`$, $`5\to6`$ and $`3\to7\to2\to3`$ and other ports self. All three answers are red. Keep $`A=\{0,2,3,4\}`$. Match the two exits to the two entries so the new edges are $`0\to4`$ and $`3\to2`$. The latter closes the retained $`2\to3`$. If its match is omitted, or if both exits name the entry to four while the reverse rule there chooses only zero, only the first splice is mutual. The surviving $`2\to3`$ creates a blue start and sink. Checking each proposed pair separately cannot repair failure of coverage.

Run `python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-to-one/check_cut.py`. It enumerates normalized loop-free edge lists with missing ports defaulted to self on four through six labels, with valid source and two sources total. It tries every eligible region and every pairing without requiring colour agreement. Among 798 graphs it checks 6,060 cuts and 6,540 pairings, comparing both incidence sets and final endpoints. It also tests the two broken matchings and both colours and joins on abstract path orders for half lengths 2, 37 and 5,117. It does not recheck the earlier local clock implementation.
