# Verification and comparison record

The [construction](write.md) is a candidate solution to the write-only question. Its main conclusion is self-contained. The separate negative control at the previous oracle uses the earlier [one-sided diagonal](../logic-oracle-space/sharpness.md) at `4e7190926f5841639eacff992f2045ea54719a8f`. The former and current oracles differ.

## Reproduction

From the repository root run

```sh
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-write
python3 -B "$d/checks.py"
(cd lean && "$HOME/.elan/bin/lean" -DwarningAsError=true "../$d/Write.lean")
node graph/github_math.cjs "$d/write.md" "$d/verification.md"
```

## Formal boundary

[Write.lean](Write.lean) uses Lean 4.19.0 with `Std.Tactic`. The declarations below belong to `WriteOnly`. The finite-tree and reservation-list proofs adapt the [previous Lean development](../logic-oracle-space/Space.lean) at the pinned revision above. The interpretation of summary queries has changed. Here even a short address can refer to a record with two very long outputs.

* `rectangle` preserves both attainable bits under a change between permitted marks. `exactException` proves the converse for adding a single mark to an empty column in a fixed record. Exactly the singleton diagonal intersections change which replies are possible.
* `recordBits` checks the restricted bit count from the rounded-root inequality. `choiceBits` and `historiesBound` check the deterministic-phase exponent and the sum over entry times. `batchWidth` checks that the number of unary bounds for one trial batch is at most $`2^k`$ at every active stage.
* `Window` requires that every singleton diagonal intersection of this record is excluded if the enclosing address is short relative to its stage. `Rules` may use any function of attainable bits on these records and of the answers at all shorter summary addresses. `stable` proves invariance under arbitrary legal changes from a stage onward by induction on the address length. It needs no restriction on the lengths of the raw words in a window.
* `preserve` combines this result with agreement on direct matching-pair probes. `budget` and `room` bound the union of previous and current probes and exclusions. `construct` chooses an infinite table recursively. `compliant` proves that the table is legal, `replay` preserves the realized negative flag through future placements and `mark_iff` identifies the marks with the final flags in active columns.
* `separation` proves the conclusion for one table simultaneously. If a timely negative in a column implies that no mark exists at that stage in that column, the whole column is empty and no active batch has a timely negative. The soundness assumption follows from correctness because all tested bounds cover an accepting run if a mark is present.

The printed reports for `recordBits`, `choiceBits`, `historiesBound`, `batchWidth`, `budget` and `room` list `propext` and `Quot.sound`. Those for `rectangle`, `exactException`, `stable`, `preserve`, `replay`, `mark_iff` and `separation` also list `Classical.choice`. There are no proof placeholders.

### Instantiation by hand

Interpret a payload as its integer with width $`k^2`$, retaining leading zeros. The width and column are implicit in a window. The formal natural-number predicates for a box are false outside this width. Inactive stages and columns that can never carry marks can be handled as constant bits.

1. For each stage and column, list one payload per exceptional restricted record and all matchable payloads obtained from the counted deterministic histories. Empty lists suffice at inactive positions. There are fewer than $`2^k`$ headers and each contributes at most $`2^{(k-1)^2+1}`$ entries. This supplies `Ban.bound`. The bit counts are formal. The encoding, path counting interpretation and this assembly of the lists are hand arguments.
2. A restricted rule tests existence over possible times, ordinary configurations and per-question transitions. For a raw pair it uses a window for the record, with its two sets obtained from the two pieces of the query path. Shorter summary questions have fixed word values along each proposed path and use the recursive answer argument. Malformed words and all other fixed answers can be evaluated locally. The ordinary state and the clock cover all links across boundaries. In particular, once a question is issued the next segment cannot see its contents.
3. An unrestricted rule can use singleton boxes for individual matching words on proposed paths. In mode $F$ no such test at an active stage is reachable by an address short relative to that stage. In mode $D$ any such test is covered by the prehistory list. For unreachable histories no window is needed. The rule may enumerate histories with arbitrary replies and then check their consistency with the supplied answers. This avoids building a list that presupposes the final table.
4. For each stage and active column concatenate the bounded deterministic trials at the eligible unary bounds, resetting the simulated inspector between trials. Remember if any trial gave a negative. Continue after that event to retain all probes. Fold constant questions into the local control. Each individual trial pays for its own writes and uses at most $`2^k-1`$ steps. Thus all summary probes satisfy `paidAt`, and the combined tree has depth at most $`2^k 2^k`$. The formal model permits direct matching probes of arbitrary lengths within this count. The flag at a leaf records the disjunction of timely negatives.

These instantiations, the transition-by-transition implementations of the two witnesses, their eventual timing, the effective enumeration, and the recursive decision procedure for the resulting set are outside the formal proof. The Lean result for arbitrary rules is structural. The concrete rules used here have finite evaluations.

## Finite adverse tests

[checks.py](checks.py) reports the following results.

* Over four possible half-words there are 256 rectangles. Of the 1,024 single additions, 108 change the possible reply set and 916 preserve it. The changed cases coincide exactly with singleton diagonal intersections. A separate two-pair relation detects the failure when the intermediate configuration is forgotten.
* For all 256 binary labelled transition relations on two states with idle self-loops, the test generates queries with prefix `00` and two-bit halves, allowing one idle step. It enumerates the complete outputs before checking the product property at a common start, cut, end and times. All 3,252 nonempty records pass. Of these, 2,094 contain at least two matches.
* The deterministic stack test reconstructs both halves on 2,650 payload and group-width combinations, including one-cell blocks and a short final group. It checks the group count, content and order. It does not measure transition time.
* The remaining checks cover 3,072 restricted record sizes, the total capacity at stages 16 through 2,048, and 122,670 nonvacuous history bounds at the largest short-address input for each tested parameter. The actual-time test at 26 versus 31 is retained from the previous ticket.
* The [background removal control](mask.md) uses a separate hand proof. On every binary string of length at most 12 the test regenerates bits at requested positions and compares the resulting decision with an explicit enumeration of unequal pairs. Exactly 2,094 of 8,191 words toggle. This tests the bit rule, including malformed words and empty suffixes. It does not implement the timer or certify any time complexity.

## Published comparisons and search limits

* [Ladner and Lynch (1976)](https://doi.org/10.1007/BF01683260) define the one-way write-only oracle tape on pp. 20–21, omit it from instantaneous descriptions and form their query graph on pp. 22–23. The [claim in the proof of Theorem 2.2](https://www.academia.edu/25899413/Relativization_of_questions_about_log_space_computability) on p. 26 bounds uniquely supported edges by configuration pairs. Their diagonal targets a language on varying input and uses a prefix construction. Here a second cut and a fixed unequal-pair background preserve **both** replies on each record across many headers. This permits one fixed blank witness per inspector. The all-path convergence convention in their section 1 is stronger than the finite-run requirement here.
* [Ruzzo, Simon and Tompa (1984)](https://www.sciencedirect.com/science/article/pii/0022000084900667), [section 4, Example 1, definition and Lemma 7](https://www.academia.edu/80787546/Space_bounded_hierarchies_and_probabilistic_computations), distinguish unrestricted guessing on the query tape from a deterministic query phase. Their short-query normalization allows a new oracle obtained by a reduction. Applying it silently would change the shared-access condition. For a restricted deterministic phase in this ticket, even the entry time and ordinary configuration determine at most one output. That argument alone fails for nondeterministic writing. The rectangle argument covers both modes. The separate prehistory count sharpens the cost of unrestricted deterministic writing.
* [Baker, Gill and Solovay (1975)](https://doi.org/10.1137/0204037), especially [Theorem 5](https://cse.ucdenver.edu/~cscialtman/complexity/Relativizations%20of%20the%20P%3DNP%20Question%20%28Original%29.pdf#page=7), already combine bounded computation coding and reservations against future changes. The earlier ticket used those ideas with a charge for query storage.

The program, history and academic indexes were searched for space-bounded oracle machines, query writing, bounded acceptance and the named authors. The local discovery sources on 27 December 2026 included S2AG CS v2 dated November 10, the July Crossref links and arXiv release 316 through December 25. The historical semantic vectors were stale. The two journal DOI searches yielded partial citation coverage for Ladner–Lynch and no resolved local identifier for Ruzzo–Simon–Tompa. External searches and article text supplied the cited locators. No priority conclusion follows.

A separate review should first test whether an admissible source can correlate the two pieces using information absent from the recorded configurations. The next checks are the per-transition charges of the two witnesses and the exact timing of deterministic regeneration. The second control explicitly compares two different oracles. The main separation uses one fixed oracle throughout. No unrelativized implication or translation to a two-head model is assumed.
