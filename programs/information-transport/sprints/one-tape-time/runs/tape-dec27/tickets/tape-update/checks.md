# Checks on the delayed row comparison

[Hand proof](motion.md) at `e734494c45afdea9f450269a8e95bd4110ac87fe` · [Splice](Splice.lean) · [Finite controls](check.py)

## What the crossing record must carry

Read a bit $x$ inside the interval, advance, test the next bit $y$ for equality to $x$, then cross on success **without advancing** in a fixed state. The exterior accepts exactly if $y$ equals its stored bit. The two accepting runs on 00 and 11 have the same starting inside state and cells, direction, crossing state and input position. With different exterior bits they cannot exchange first rows. On the exterior storing one, no suffix starting with zero works. The converse fails too. Recording the current symbol on the far side of the crossing separates them.

The [Lean file](Splice.lean) proves the following more general exchange rule. Take an accepting computation with a currently active store and an inactive store. A transition reads the public state, the active store and the current input symbol (possibly the endmarker). It may rewrite the active store and pause or advance. On switching stores record the next public state, the remaining input length and the new input symbol. With identical records, take the initial state and active store of the first run and the inactive store of the second. There is an accepting input preserving all the first run's symbols advanced over before its first switch.

* `splitFirst` peels a segment and proves that replacing its unread tail preserves that segment given matching length and current symbol. The unconsumed position may already have been read.
* `splice` alternates the two runs by induction on the number of switches. `rowOnReference` gives the precise whole-row conclusion on the reference configuration.
* For the tape interpretation use the interval and its exterior as stores, with public finite control, active side and head position relative to the center. A step writes only on the departing side. At a switch the possible coordinates are the four cells on the two boundaries. For fixed radius, side and direction determine the coordinate. Remaining input length equals total suffix length minus the input index. This instantiation and the bound on record counts are hand arguments. The Lean rule permits nondeterminism. Determinism enters later when predicting the next row.

## Replay

From the repository root, with Lean on the path, use

```sh
ticket=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-update
(cd lean && lean "../$ticket/Splice.lean")
python3 -B "$ticket/check.py"
node graph/github_math.cjs "$ticket/motion.md" "$ticket/checks.md"
```

The pinned Lean 4.19.0 printed only `propext` for all three declarations. No external Lean library is required. The model translation, circuit construction, probabilistic bound and asymptotics of the hand proof are outside this file.

The Python tests found two invalid ordered exchanges without the symbol and none with it. They checked 1,247 fast budgets with up to four rounds and four radii, reusing all later moves in each averaging test. They verified the exact exponential moment through seven rounds on an adaptive one-of-four predictor. Finally they checked integer margins for the circuit, catalogue, record and view estimates for one quadratic threshold, one fourth root and one square root, all at $`L=262144`$ with $`H=18`$ and seven full rows. Only parameter arithmetic is used in these large examples. These tests do not constitute an independent review.

## Disposition of the prefix comparison

The UPDATE prediction was logged at 05:49:34 UTC before receipt of the SYNTH result. The [SYNTH comparison](https://github.com/amcnamara/research-complexity/blob/5e54b69c36885afff1821865a14394a0f1c3ed76/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-synth/prefix.md) strengthens pairwise discrimination by constructing one forcing exterior per live pattern. This matters for literal initial segments, where an enclosing subcube containing the all-zero address has only one equal-weight copy. I retain its actual future-read criterion as a separate route to a single charge. Its padded reversal control allows one final sweep for all the cuts. The implication to additive cost is still missing there.

Here the selecting suffix is different. Exact acceptance of **every independent sequence** of copied rows is used to test the view before each arrival. A short local segment must belong to a small list unless enough information subsequently crosses its boundary. A single sweep can no longer be counted as many payments. No conclusion from SYNTH is needed in the proof.

## Search boundary

The initial local revision was `8f1243b20475564124ce5ec3b8fdce1a4ebe93e6`. Program searches on one tape, residuals and Lupanov synthesis located the [alternating baseline](../../../../../../BASELINE.md) and the two hardness-magnification comparisons linked in the proof. Searching for crossing sequences in the formal libraries returned [CSLib Frontier's single-tape declarations](https://github.com/cslib-community/cslib-frontier/blob/5e232e88820c060d511553d42682003091bc816a/CslibFrontier/Computability/Machines/Turing/SingleTape/CrossingSequence.lean). The extra pausable input is essential to the exchange rule above.

The academic graph reported S2AG CS v2 dated 10 November 2026 and arXiv changes through 25 December. Both directions of citation search were probed for the [CHMY journal paper](https://doi.org/10.1007/s00224-022-10113-9) and [Golovnev et al.](https://doi.org/10.4230/LIPIcs.ICALP.2019.66). Some publication and preprint identifiers, including the recent Zenodo records in the [program comparison](../../../../../../LITERATURE.md), had no resolved edges. The local semantic search fell back to lexical results on stale vectors. I consulted the public versioned texts linked in the hand proof. Priority for the combination and coverage of later versions remain open.
