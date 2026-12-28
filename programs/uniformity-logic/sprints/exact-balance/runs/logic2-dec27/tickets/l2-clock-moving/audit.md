# Dependencies, comparisons and checks

CLOCK · [Candidate finding](moving.md) · [Monotone comparisons](thresholds.md) · [Word fractions](fractions.md) · [Graph batch](prefix.md) · [Adverse case](control.md)

## Which implication changed

The starting conditions, existing reviews and new proof have different scopes.

* [SYNTH, equation (1), a8dc7890e](https://github.com/amcnamara/research-complexity/blob/a8dc7890e3ae043dc14ffbea661fef3810ab5882/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-census/clock.md#conditional-result) concerns one deterministic procedure with vanishing fraction of promised errors **uniformly** over eligible moving tables. It already has a conditional consequence on sparse blocks. [The new proof](fractions.md) only uses a fixed bound $`2^{-36}`$ on that fraction and first obtains a power bound even on blocks of arbitrary fractions. The [sparse corollary](moving.md#every-promised-label-in-the-census-regime) uses the SYNTH construction with the new parameters. It does not drop the support bound for recovery of **every** promised label.
* [The closed shell review, 6ccfbedc4](https://github.com/amcnamara/research-complexity/blob/6ccfbedc43d44179fba6ece521f7cf8bd3cf1933/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-shell/review.md) concerns **power rates**. Its charge at [the true pair of windows](https://github.com/amcnamara/research-complexity/blob/6ccfbedc43d44179fba6ece521f7cf8bd3cf1933/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-shell/charges.md#a-prefix-argument-belongs-to-at-most-one-selected-pair) shows the source of the polynomial loss from using only a mean over prefix positions. The old union over short descriptions after shrinking the width still needs a power to spare. Our proof obtains one by comparing all possible Boolean vectors under monotone maps **before** taking any such union. Its word-prefix version yields (19), useful even for the worst cut. We use the reviewed delay identity for the mixed version of (17). The individual version reads a different pair directly.
* [PRIOR, 6e7758e8e](https://github.com/amcnamara/research-complexity/blob/6e7758e8e8a01d43742b74119aae7b375d76f1fb/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-promise/transfer.md#statements) treats selection and arbitrarily small upper error densities for each fixed description with a common exponent. Bounds valid eventually for one fixed description can have an initial exception covering every queried length of a moving one. The [linear encoding comparison](https://github.com/amcnamara/research-complexity/blob/6e7758e8e8a01d43742b74119aae7b375d76f1fb/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-promise/lengths.md#linear-expansion-when-the-message-is-supplied) highlights the problem of producing code bits from the machine itself. Our instruments are monotone in the threshold labels and check positive empirical certificates inside the given deadlines.
* [The previous common-sequence proof, f6126d63a](https://github.com/amcnamara/research-complexity/blob/f6126d63a72b1ac54edfea2bc8b57ad1cc112eb2/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-repeats/bands.md#computing-the-record-without-the-true-counts) fits independent incoming offsets on two empty margins of each band. [The plain-mean control](control.md#starting-with-just-vanishing-mean) uses those margins and a count recurrence in place of enumerating compressed records. In the main transfer the predictions are generated directly and the cumulative error is charged without any fits. The [earlier restriction](https://github.com/amcnamara/research-complexity/blob/f6126d63a72b1ac54edfea2bc8b57ad1cc112eb2/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-repeats/shared.md#direct-votes-on-the-complete-instance) has different hypotheses. Here we certify functions of several labels jointly and use a separate guarantee on each table.
* The graph premise remains the [original exact CLOCK layout](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#transfer-to-one-graph-size) under [the reviewed compiler assumption](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md). Each frame still refers to one table, one word and one exponent. Neither an input graph nor a family of new sentences is used. A width estimate or a decoding cost alone gives no lower bound on unrestricted decision.

## External sources

**Sampling.** The power sequence in (2) uses [Alon, Goldreich, Håstad and Peralta, 1992, section 5, Construction 3 and Proposition 3](https://johanhastad.se/almostindep.pdf#page=10) ([article](https://doi.org/10.1002/rsa.3240030308)). The [addendum](https://www.csc.kth.se/~johanh/almostindepadd.pdf) points out a circularity in a proposed economical way of obtaining the field representation. The direct enumeration cost in [the index proof](thresholds.md#fitting-the-entire-family) avoids that issue. The idea of choosing a vertex and then pairwise independently sampling its neighbors is in [Goldreich, *A Sample of Samplers*, Corollary 5.9, p. 15 of the author version](https://www.wisdom.weizmann.ac.il/~oded/PDF/samplers.pdf#page=15), also [ECCC TR97-020](https://eccc.weizmann.ac.il/eccc-reports/1997/TR97-020/index.html) and [the published survey](https://doi.org/10.1007/978-3-642-22670-0_24). I could read the indexed corollary and description, but the live author PDF returned a temporary outage on reopening. I did not check numbering across editions. We use the second moment for a rare disagreement and the variance for a possibly dense set on the same rows. Equations (2)–(4) include those calculations.

**Monotone coding.** [Buresh-Oppenheim, Kabanets and Santhanam, 4 December 2006, Theorem 1 and section 3](https://www2.cs.sfu.ca/~kabanets/papers/NPAmp.pdf#page=6) ([ECCC TR06-154 version record](https://www2.cs.sfu.ca/~kabanets/Research/monotone.html)) study monotone codes, including a minimum-distance restriction and comparison via majority. [Gopalan and Guruswami, Theorem 4](https://www.cs.cmu.edu/~venkatg/pubs/papers/det-NP-journal.pdf#page=3) and [Definitions 4–6](https://www.cs.cmu.edu/~venkatg/pubs/papers/det-NP-journal.pdf#page=7) give the balanced relative-distance and deterministic local-decoding comparison. I used the author journal text for numbering, with the [journal record](https://doi.org/10.1016/j.jcss.2010.06.008) and [2008 conference version](https://people.eecs.berkeley.edu/~venkatg/pubs/papers/det-NP-ccc08.pdf) distinguished. Compare also [Mossel and O’Donnell, Theorems 1–2, p. 4](https://www.cs.cmu.edu/~odonnell/papers/monotone.pdf#page=4) ([2003 article](https://doi.org/10.1002/rsa.10097)) on recursive majority under random noise. Here two arbitrary strings can both be unbalanced. A different member of the family may separate each pair. The guarantee is uniform over every such member and decoding may take exponential time in the number of labels. Recursion on one fixed threshold or average separation over a uniformly random member is unnecessary.

**Census.** [Glaßer and Hemaspaandra, 2000, proof of Theorem 2.6 and historical discussion in section 3](https://arxiv.org/pdf/cs/0007025#page=3) ([publication](https://doi.org/10.1145/356458.356459)) describe using the ordered list at the correct guessed count. The changing thresholds, common observations and coded tuple for the sparse application are [SYNTH's](https://github.com/amcnamara/research-complexity/blob/a8dc7890e3ae043dc14ffbea661fef3810ab5882/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-census/checks.md). The main power transfer needs no census assumption. The trial population in it is the [DECIDE sliding-window construction](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/bit.md#from-a-seed-population-to-forced-replies), interpreted for a word prefix and one threshold per column. We rely on the earlier hand proofs of [the movement loader](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/loader.md) and [shared row verification](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#one-shared-row-sequence) as specified in (11)–(12).

## Search limits

I searched the program index and cumulative research history by moving descriptions, shell errors, cumulative counts, threshold amplification, coarse approximations and monotone codes. I checked the cited proof files, searched the academic index and web for code distance, monotone amplification, expander sampling, limited independence, noise sensitivity and census. I queried publication and preprint records where identified, with samples of references and later citations. These include the survey and small-bias article, ECCC manuscript, journal code paper, recursive majority and census papers above, and [O’Donnell's hardness amplification record](https://doi.org/10.1145/509907.510015). A later citation, [*Hardness Amplification for Real-Valued Functions*, CCC 2025, abstract](https://doi.org/10.4230/LIPIcs.CCC.2025.2), considers sums on products of independent instances. This does not supply a CLOCK row on the same constrained menu of unary lengths.

The search snapshots were S2AG CS v2 of 10 November 2026 (CS citing papers since 2020), arXiv 316 through 25 December 2026, Crossref links of July 2026 and selective updates. The historical and DOI vectors were stale and several reference lists were empty, including the monotone-code records. I found no complete local citation trail for TR06-154 or separate journal identifier for that version. No search here establishes priority. I found no verified prior theorem giving exactly (1), (9) or the full prefix equivalence. The finite coding argument includes proofs independently of any priority finding.

## Reproduction and status

Run these commands from the checkout root with the prebuilt packages. The new checks passed on Lean 4.19.0 with Mathlib at the revision below. The 17 printed declarations use only `propext`, `Classical.choice` and `Quot.sound` in union.

```sh
set -e
t=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving
for f in amplify decode prefix
do
  python3 -B "$t/$f.py"
done
(
  cd lean
  packages="$HOME/Workspace/math/.lake/packages"
  test "$(git -C "$packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  export LEAN_PATH="$(find "$packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  for f in Moments Amplify Decode Prefix
  do
    "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true "../$t/$f.lean"
  done
)
```

* [Moments.lean](Moments.lean) proves the spectral inequality given centered Parseval and multiplier bounds, the ordered distinct-index identity and its finite sum, and the two moment estimates from (3). [Amplify.lean](Amplify.lean) checks the passage to a single crossing and the shrinking logarithmic budget. [amplify.py](amplify.py) enumerates actual field shifts and profiles.
* [Decode.lean](Decode.lean) treats distance against separately damaged strings, leaf exposure and the total column charge. [decode.py](decode.py) checks finite minimax recovery, pairwise word counts and thresholds.
* [Prefix.lean](Prefix.lean) treats clipping, cuts, aggregation, window and horizon inequalities. [prefix.py](prefix.py) exercises the arithmetic estimates, real positions at example polynomial parameters and the final boundary move.

I also ran the following earlier checks. The census suite includes its own pinned motion and count replays. The supplied proof files for the other three directories matched the linked revisions above.

```sh
set -eo pipefail
t=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets
git diff --exit-code a8dc7890e3ae043dc14ffbea661fef3810ab5882 -- "$t/l2-synth-census"
bash "$t/l2-synth-census/replay.sh"
for p in check-shell/weights check-shell/promises prior-promise/blocks clock-repeats/bands; do
  python3 -B "$t/l2-$p.py"
done
```

These checks passed. They include 77,670 census profiles, 146,598 marker transcripts, 120 late spikes, 9,216 fits of common records, and 196,611 square prefixes in the band control. The finite files never assume that an independent test of a given clock description has been performed by Lean. The Walsh interpretation, physical table construction, asymptotic parameter bounds, graph semantics and complete transfers remain hand proofs. In particular the common-sequence and shell reviews of other statements do not independently verify this result.
