# Verification and scope of the third-read bounds

**Candidate for the local obligation.** The [upper bounds](bounds.md) and [tape](tape.md) concern exact source paths in explicitly printed reciprocal graphs. Both maps have arity at most two. The parameter $e$ counts coordinates with a third read across the two maps together, with no coordinate read more often. The [parent](../bit-occurrence/two.md) at `35be748c1f539418f2a954ecfce889e1b1f267cc` gives the bound $3M$ for $e=0$. I worked on that argument and its carry example. Before comparison I predicted that a bounded set of third reads could be reused by rotating the data through a fixed control, and tested whether even one such read could defeat the distance argument.

It does defeat that argument. The length bound itself survives for $e=1$. The active coordinate count also gives a quadratic bound for $`e\le3`$. The tape at `02093df8e526595479ec5c1f3504ab8622039266` achieves exponential length with $e=17$. Its two constant colour rows exclude every red incidence, including on malformed states. Both the one-read example and the tape have a constant blue answer. The comparison addresses path lengths only. It leaves the promised decision question, general cycle lengths and the possibility of shortening paths while preserving both colours open. All arguments use deterministic maps with complete tables and wiring, with no oracle, randomness or approximation.

## Reproduction

From the repository root, use Python 3.10 or later and the Lean 4.19.0 toolchain selected in `lean/`.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-excess-uses
python3 -B "$ticket/tape.py"
python3 -B "$ticket/controls.py"
node graph/github_math.cjs "$ticket/tape.md" "$ticket/bounds.md" "$ticket/verify.md"
(cd lean && export PATH="$HOME/.elan/bin:$PATH" && lean "../$ticket/Scan.lean" && lean "../$ticket/Copies.lean" && lean "../$ticket/Delays.lean")
```

* [Tape checks](tape.py) price all translated rows, identify the seventeen coordinates by name, and check the launch, each counter word, every reciprocal step and the last failed proposal for $`1\le n\le6`$. The lengths in order are $`126,366,966,2406,5766,13446`$. The argument for arbitrary other components uses the colour rows directly.
* [Controls](controls.py) check the distance jump on the 25 paths with both layer counts chosen from $`\{2,3,7,25,100\}`$. For each $`1\le m\le6`$ they also test every pair of delays in $`[1,m]`$, every odd-weight table and every initial word of length $m$. The 27,600 sequences agree with the prescribed period for $4m$ comparisons after the proved starting time. This includes coincident delays.
* [Scan.lean](Scan.lean) checks the port inverse on all flag pairs, the three actions, launch and failure test without axioms. `ExcessScan.scans` sums the proposed scan counts with `propext` and `Quot.sound`.
* [Copies.lean](Copies.lean) proves `ExcessCopies.short` for a simple projected path starting at zero, with every coordinate varying, signed forward copies and backward copies except at one root. It derives reachability of the root, the depth shifts and a repeated word if the length reaches three times the number of coordinates. It uses `propext`, `Classical.choice` and `Quot.sound`.
* [Delays.lean](Delays.lean) checks the odd-weight table classification without axioms. `ExcessDelays.driven` checks the three-block argument and `nor_period` checks the sum of the delays, both with `propext` and `Quot.sound`. The constant block in `flat` also uses `Classical.choice`. For that lemma start the decreasing sequence at $M-p$ and complement an increasing sequence first. To apply the infinite-sequence statements on a finite segment, extend any periodic drive by repeating its period and continue the recurrence from its existing history. The equalities used in the proof are all within the original segment.

The remaining paper arguments include the stabilized face and incidence count, the affine feature argument, reduction to scalar recurrences and their assembly, physical wiring, rotation and induction over digits. The checks are by the author. Independent review is pending.

## Comparisons

* [Enciso and Just, Part I, v2, Theorem 1 and section 1](https://arxiv.org/pdf/0711.2799v2#page=3) give long periodic orbits and use a circular tape. [Just and Enciso, Part II, v1, Definition 1 and Theorem 2](https://arxiv.org/pdf/0801.4556v1#page=3) relate very long cooperative orbits to a high fraction of copy rows. [Just and Enciso, 2013, Theorems 1 and 2](https://link.springer.com/article/10.1186/1687-1847-2013-313) relate periods to degree limits and the fraction of biased functions in one network. Here both printed maps must share a single incidence budget, carry consecutive words in opposite directions, and produce a source and a sink. The number of exceptional inputs is absolute even as the tape grows.
* [Noual, v2, Proposition 1, parts 2 and 3](https://arxiv.org/pdf/1011.3930v2#page=2) gives divisibility constraints for periods of double circuits, including by the sum of the two lengths for two negative sides. See also [Demongeot et al., Theorem 6](https://arxiv.org/pdf/2204.10686v1#page=16) on periodic configurations and the [related chapter](https://doi.org/10.1007/978-3-030-92551-2_11). The two-feedback calculation here also bounds the transient. A finite source path can terminate before any attractor, and the single-feedback case can have an external periodic input.
* The shared index was searched for joint input occurrence and long Boolean network orbits. The offline academic graph was searched for long orbits and double Boolean automata, with reference and citation checks under the preprint identifiers, the chapter and 2013 DOIs, and the related 2011 title [listed by Enciso, item 16](https://webapps.math.uci.edu/~genciso/publications.html). The November 10, 2026 S2AG CS subset filters citing years before 2020 and abstracts before 2018. The arXiv release 316 supplement ran through December 25, 2026 and the Crossref to arXiv matches use July 2026 data. The two early preprints lacked resolved S2AG identifiers. The 2011 journal text and exact correspondence of editions remain unchecked. These comparisons establish no priority claim and no external result is assumed in either proof.

The first open case for the threshold is $e=4$. In particular, two nonaffine active rows in each direction exhaust that budget while escaping the single-row recurrence. A bound for two interacting rows, or a smaller reciprocal construction, would narrow the interval $`[4,17]`$.
