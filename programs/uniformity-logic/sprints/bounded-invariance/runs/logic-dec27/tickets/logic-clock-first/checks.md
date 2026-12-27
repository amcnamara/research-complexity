# Verification of the two oracle requirements

CLOCK · [coarse certificates](oracle.md) · [inclusive diagonal](diagonal.md)

## Local proofs

From `lean/` run `~/.elan/bin/lean -t0 -DwarningAsError=true` on each Lean path prefixed by `../`. All named declarations checked under the pinned Lean 4.19.0. Printed axioms were subsets of `propext`, `Classical.choice` and `Quot.sound`.

* [Exposure.lean](Exposure.lean) defines the two parity classes of finite rows recursively. `switched` proves that flipping any fixed position maps the even list to a permutation of the odd list. `exposure` bounds the number of changes over all pairs of an even row and a position by $`2B`$ times the number of even rows when each endpoint designates at most $B$ positions and a change entails a designation at one endpoint. Apply this with $`2^{16\ell}`$ positions and $`B=2^{2\ell}`$. Condition on the key and all free data other than that parity row and the position. In the application, canonical earliest paths for a given endpoint depend only on the resulting row with those data fixed. Replay gives the designation implication.
* [Switch.lean](Switch.lean) codes the dyadic levels in increasing order. Interpret an out-of-range natural label as zero. Under finite use and stability of local tests with later levels off, `earlier` removes all current and later choices. `consistent` verifies every label of the successive computation against the full sequence. `frozen` keeps a prefix unchanged under any modification agreeing on the associated truncated tests. In the application the tests return the required labels, and activation at a later stage cannot be read by the earlier truncated tests.
* In the same file `capacity` and `collision` prove that correctly answering all inclusive thresholds on $`2^j`$ alternatives needs at least that many distinguishable views. Apply `collision` with its larger exponent $`j=k/d+1`$ and smaller exponent $`k/d`$. The view is the accessible label vector, coded with zero padding. Other data are common. Query at the midpoint after the selected sublist entry of index $r$ returns yes exactly for activations of index at most $r$. This uses the shared deterministic transcript at each horizon and the actual charged bound on all verifier words.
* [Spacing.lean](Spacing.lean) and the [spacing replay](spacing.py) cover the opposite direction and rounding as described [in the precision note](precision.md#checks).

The connections between oracle machines and these finite hypotheses are hand arguments. In particular Lean does not implement the machines, the union bounds over all choices, the infinite computable fixing or the full equivalence.

## Replays

Run `python3 -B adverse.py` from this directory. The [finite tests](adverse.py) use reduced tables for the combinatorics and exact integer exponents for the large budgets.

1. Two tests with adaptive probes on eight-bit rows give 1,024 even-row and position pairs. The earliest times change in 416 cases. Only the old path set touches the changed bit in 86 cases, and only the new set in 94. Checking just one side loses cases.
2. For each of three levels check all 256 Boolean tests on three possible label bits. The numbers satisfying the local stability condition are 2, 4 and 16. They agree exactly with the tests depending only on the strictly earlier bits. The 128 assignments of one such test to each level have the computed unique fixed point. Testing an isolated change just from all zeros misses, for instance, the conjunction of two later bits.
3. Of 496 label and key guesses across five possible widths in the reduced address test, one is odd. Another 7,890 checks cover the first-time block assignment, the bound on the level from the rounded numeral and the approximation, including power boundaries.
4. Check the first ten stages for zero precision and for $`h(j)=\lfloor\sqrt j\rfloor`$. For zero precision the first stage has $`k=64`$, $`d=2`$, 17 label bits and a budget of 32 such bits. The horizon after the earlier activation of a collision is at least $`2^{30}`$ from either first hit. This is the arithmetic of the stage if its caller trials complete. The program never allocates the astronomical oracle.
5. Exhaust all 65,536 tables of four views on eight candidates with stride eight. For each, select a collision and exercise both possible checked answers at the intervening horizon. Either reply can be falsified by choosing the corresponding activation.

There is also an ordinary test of the **quantization formula** across descriptions. At $`h=0`$ the compiler in the oracle construction keeps just the highest bit of $`t+1`$. A deterministic source with a chain of $`t=2^j-2`$ transitions has $`q=2^{j-1}-1`$ and $`t-q=2^{j-1}-1`$. This includes $`j=1`$ and has unbounded premature intervals as $j$ varies. The arithmetic uses no oracle. The existence of the matching short certificates for **all** sources uses the constructed oracle. No single nonempty machine is claimed to have an unbounded gap between its own two fixed first hits.
