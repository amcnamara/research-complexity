# Validity-invariant length failures

**Candidate for [uniform](../../../../../../OBLIGATIONS.md). Partial result at wind-down.** Every disjoint tally $`\mathrm{NP}`$ pair occurs up to common padding. Every failure language is in tally $`\Sigma_2^{\mathrm P}`$. I did **not** establish that every disjoint pair at the latter level occurs or that every failure language has a tally $`\mathrm{NP}`$ certificate.

## What survives the change of equivalence

Work at the [exact binary length](sparse.md#model) with a genuine paid shared verification result, the ordinary source and inverse convention, at most $`(M+2)^3`$ invalid names, every fitting predicate, and identical replies at the same length and width for equal validity and predicate functions on all names. Each fixed test has one deterministic polynomial clock. Mixed inputs still require invariance. Freeing one old map gate [breaks the parent proof](prior.md#the-precise-loss-from-the-previous-construction).

* [Single output](sparse.md) realizes every disjoint pair obtained by guessing a row and comparing the exact circuit size of an explicit list indicator to a unary threshold. Unlisted values are all zero. This includes the tally $`\mathrm{NP}`$ lower bound.
* [Two shared outputs](joint.md) gives the stronger transfer (8). Require the verifier and predicate to fit prefix and total thresholds with one common control bit. Retaining this bit when restricting a clean copy avoids an extra gate for the predicate. [Decoding](decoding.md) recovers a guessed row through repeated input positions of the paid verifier, even across different maps and gate lists. This permits a varying suffix budget and a common padded length. The variant with an additional reader needs invariance also on the specified unintended restrictions.
* [Converse](converse.md) gives an exact characterization by (8) if a miss on a nonempty invalid list in a two-coordinate face exists at every bad length, and the test's response on such realizable forced tuples is polynomial-time computable from their explicit lists. The two constructed tests satisfy these conditions. The maximum prefix always leaves a suffix of size $`2^\lambda-1`$. This last arithmetic fact is unrestricted.
* [Certificate bounds](limits.md) separate verifying a submitted print from certifying that some eligible print exists. Counting via repeated uses yields certificates in the near-linear regime on a face. [Variation](variation.md) and [restoring the fixed positions](reserve.md) extend this to additional cases, including certain shared paths. [The final counting argument](diameter.md) bounds the size of circuits with a sparse fibre containing two opposite words and determines the equality cases.

The first open certificate step is present even for an explicit list. A short circuit covering all required entries need not reject every unlisted entry. A universal upper bound here would imply tally $`\mathrm{NP}`$ membership for **every** unary existential projection in (8). Conversely that projection bound only suffices for the stated restricted class. Arbitrary readers can use syntax, and no general polynomial procedure for reproducing their replies from lists was shown. Outside the face case I have no general exact-cost map normalization. In particular the extra-slot analysis does not cover arbitrary varying signals reconverging in the verification cone. None of the upper arguments certify arbitrary tight prints.

## Implication for uniformity

[Choosing an index](limits.md#choosing-one-index) from the length means separating the two disjoint failure languages. A length advice bit suffices nonuniformly. Universal polynomial-time choice implies polynomial separability of every disjoint pair in (8), hence of all disjoint tally $`\mathrm{NP}`$ pairs and consequently $`\mathrm E=\mathrm{NE}\cap\mathrm{coNE}`$. The stronger implication $`\mathrm E=\mathrm{NE}`$ via full tally $`\Sigma_2^{\mathrm P}`$ realization remains conditional.

One machine on the bounded domain can directly find a valid name by inspecting at most the cap plus one distinct names, then evaluate the predicate on **that same name**. It works regardless of which fixed coordinate succeeds at the length. This procedure does not choose one index for every request of that length. The unrestricted canonical pair has no corresponding bound on invalid names. Its arbitrary polynomial-time separation question remains open here.

## Evidence

These are author checks. [Prior work and exposure](prior.md) and [the all-equal comparison](diameter.md#attribution-and-limits) are separate from the proofs. Priority is unresolved. No independent review is claimed.

Run from this ticket directory with the indicated sibling math checkout for Lean.

```sh
python3 -B audit.py
python3 -B paths.py
python3 -B decode.py
python3 -B joint.py
bash replay.sh
```

* The arithmetic and construction audit covered 70,057 rows, 227,476 attempted prefix increases, 1,013 thresholds, 14,344 graph compositions and 673 copy enlargements. The path audit reached five side variables with 14,592 trees, 186,912 paths and 2,336,752 boundary cases at width five.
* The decoder was checked on 6,077 small nonempty fibres and 96 repeated encodings. The joint checks included 457,700 common-length rows, 7,569 small split comparisons, 1,356 copy cases and 12,231 mixed edits. These are finite checks. They establish no complexity separation.
* Pinned Lean 4.19 replay passed. `Validity.source`, `Validity.realizes`, `Shift.reciprocal` and `Shift.force` report `propext`. `Shift.serial` uses no axioms. `Validity.ceiling`, `Validity.clean`, `Validity.trim`, `Shift.invalid`, `Headers.suffix` and `Headers.larger` report `propext`, `Classical.choice` and `Quot.sound`. The proofs cover the stated map identities, cut identities, finite counts and header lemmas. The wiring-to-count reductions, programs, decoder, full complexity claims and final sparse-fibre proof are mathematical arguments outside the formal checks.
