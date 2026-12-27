# Which information must be available at a request?

**Candidate for the barrier obligation.** Keep the full signed decision and observations of [the parent](https://github.com/amcnamara/research-complexity/blob/38a2dc25d62a7f89a242b1139c44d5477467b454/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-correction/comparison.md) at $`m=2^a`$, $`k=\lfloor3a/4\rfloor`$, $`w/a\to\infty`$, $`w\le a^2`$. I wrote that comparison. The assignment asked whether one row copy can provide the timing while the second checks it. The [transfer](transfer.md) leaves both copies of the unchanged rows **in their old joint order**, with the column copies. Whichever copy arrives first can trigger the source's computation and the other remains available for validation. This avoids reconstructing either position after the marker.

| Available operation | Movement proved here |
|---|---|
| Distinguish three actions at the current work cell on sparse accepting source runs, for any layout | $`T+O(m)`$ given source movement $T$ |
| Arbitrary source with a deleted prefix followed by repetitions of a fixed pattern starting with a live slot | $`T+O(m)`$ when the prefix includes a payload slot |
| Identify every live or inserted row slot at the old request position, with paid excursions allowed | $`\Theta(m^2)`$ in the worst example with linear source and target |

The [first two conclusions](transfer.md) concern one fixed deterministic control for a given source and fixed local rules or pattern. Both are exact on wrong lengths, malformed pairs, payloads and signs. The source bound covers all finite inputs. A stronger request schedule also permits a length-only source bound with a paid quota check. The unchanged part may have linear size and contain the arbitrary string in the parent's compact replay obstruction. The parent also proves additive $`O(m)`$ gate transfer, which is unchanged.

**Why test all sparse positives?** In [the negative control](layouts.py) put the front slots of unchanged rows first, followed by changed pairs, unchanged mirrors, columns and payload. A predictor sees whether that first block is all zero. If it is, take two live bits at the two slots for one changed signed address and insert zeros at two unchanged mirror slots instead. This modification agrees on every unchanged-row positive, since those always hit the first block. Now send an empty front selector, two hits at the start of the live mirrors, the zero column with correct copies and zero payload. The simulated input selects a changed row with correct copies and four ones. It accepts. The real addresses are invalid. This explains why the soundness test also looks at accepting traces for changed rows. It falsifies the weakened test as a guarantee for a supplied predictor.

**Scope of the obstruction.** The [quadratic cost](cost.md) applies to a specified sequence of decisions with a spatial requirement. Even arbitrary sparse live input, an arbitrary work tape at the first emission, and unbounded excursions do not suffice for cheap local emission. Replacing the narrow binary countdown with a full sweep on another track during that phase removes the obstruction on the same tables. The proof gives no superlinear lower bound on their optimum. Likewise a source whose requests collide at one local key can still have an equivalent implementation with different keys.

**First missing implication.** General transfer would follow from a conversion making the projection available on sparse positive runs for every linear source, with comparable movement and one head. For a negative answer one would have to rule out replacement implementations for the target. The first test worth reopening is to batch long runs that are known to be all zero, delivering just their count and the next live event while preserving the source state. The example makes individual instructions expensive precisely where a single zero test would suffice. This is a recommendation for a separate decision. Neither the general movement implication nor a class consequence follows here.

## Attribution and external comparison

* Pippenger and Fischer, [JACM 26 (1979)](https://doi.org/10.1145/322123.322138), [Section 3, pp. 374–375, Theorem 3](https://www.khoury.northeastern.edu/~viola/classes/papers/PippengerF-Oblivious.pdf#page=14), define input-independent head movements and give an on-line simulation for one-dimensional transducers with two storage tapes and $`O(n\log n)`$ time. Here even a prescribed sequence of work positions at fresh input requests can revisit a cell too often to store a separate label for each request. The positive test permits data-dependent work between requests and requires agreement just for labels on specified accepting runs. The ambient machine has one work head and pays for movement.
* Yamakami, [v1, 18 July 2010, Section 3, pp. 3–4](https://arxiv.org/pdf/1007.3021v1#page=3), [IJFCS 21 (2010)](https://doi.org/10.1142/S0129054110007659), gives the paired input/advice convention and recalls the equivalence with advised finite automata there in Lemma 3.1. Advice aligned to every incoming symbol would immediately supply the labels. Here preparation lives on a separate work tape. Reading a label at the current input time must be justified. The original sparse source receives no extra stream.
* Dvir and Wigderson, [Theory of Computing 6 (2010), Corollary 1.5 and footnote 4, PDF p. 5](https://theoryofcomputing.org/articles/v006a012/v006a012.pdf#page=5), give quadratic time for one-tape online nondeterministic simulation of two-tape real-time nondeterministic machines. The quantitative obstruction here has a different target. The old decision already has a linear one-head reader. We require an explicit sequence of binary actions near the source's request locations, charge work moves and allow free initial contents. Their simulation theorem does not impose that requirement on an arbitrary equivalent decision.
* The [earlier tape order calculation, equation (2)](https://github.com/amcnamara/research-complexity/blob/7537ff71260e96a50c3e106df94b4b73373e31ee/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-order/order.md) supplies the monotone input-position count used for the return records. The [earlier local-action agreement test](https://github.com/amcnamara/research-complexity/blob/fe4311c77ac8d2d051f729d66e88a174732f4759/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-window-prefix/carry.md) permits absolute time and cursor in its keys. In the present test the label must be available before the bit is seen, without either coordinate in the control.

I compared the published program evidence, historical index and Lean libraries under one-head access, oblivious schedules, input order, monotone cursors, crossings and agreement on accepting paths. Historical vectors were stale. I checked the primary statements above and the offline academic graph. Its S2AG CS v2 snapshot is dated 2026-11-10, with CS-to-CS edges from citing years 2020 onward and abstracts since 2018. The arXiv collection is release 316 through 2026-12-25 and the Crossref links are from July 2026. One broad abstract query exhausted the local database's temporary space limit. Narrow title and identifier searches succeeded.

The local citation and reference passes returned 68 S2AG citations for Pippenger and Fischer, six for Yamakami under either the arXiv or journal ID, zero for that extended abstract, and zero and five for the two indexed Dvir and Wigderson records respectively. No outgoing S2AG references were returned for these lookups. The Crossref pass did return three references for the Yamakami extended abstract. Coverage of older papers and edition links is incomplete. I have not checked equivalence across all editions. Priority for these particular transfer and obstruction statements is unresolved.

## Reproduction and verification coverage

[LiveCopy.lean](LiveCopy.lean) compiles in Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. For fixed parity it represents a live request by `none` and an insertion by its supplied bit. The formal state may contain the whole work configuration. Between requests it uses a deterministic transition on a supplied bit. The following are the results of `#print axioms`.

| Declarations | Verified statement | Axioms |
|---|---|---|
| `exact_feed` and `live_transfer` | A completed guided interaction on an honest trace is exact expansion, and agreement just on sparse positives suffices given sparsity of projected positives | `propext`, `Quot.sound` |
| `local_map` | A local table exists exactly when equal keys require equal labels | `propext`, `Classical.choice`, `Quot.sound` |
| `cursor_count` and `return_count` | Adding ranks embeds monotone cursors into subsets, giving the bound for all return records in (1) | `propext`, `Classical.choice`, `Quot.sound` |

The decision embedding, sparsity premise, halting, movement, reconstruction from recorded returns, asymptotic estimates and witness choice are hand arguments. The proofs have no independent verdict in this return.

[layouts.py](layouts.py) uses the [parent's pinned table and signed decision functions](https://github.com/amcnamara/research-complexity/blob/38a2dc25d62a7f89a242b1139c44d5477467b454/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-correction/check.py). At $`a=4,5,6`$ in both directions, two data columns change and one shared column depends on a digit on the changed rows. The six source orders are logical, reversed, seeded shuffle, separated and interleaved copies, a deleted prefix, and a prefix with a period-three tail. The tests exercise all signed pairs and both parities plus empty and duplicated selectors, broken mirrors within and across branches and sign faults. There were $`675{,}840`$ same-length checks, $`122{,}880`$ truncation or extension checks and $`8{,}304`$ proper-prefix checks. All $`61{,}440`$ malformed row mirrors sent to the source were rejected. These checks use a direct source decision and prepared schedule. They do not measure source movement.

[motion.py](motion.py) charges each unit move within the two counter routines. It starts after preparation of a quotient and unary remainder, omitting directory setup and copying. The gap test passed $`3{,}302`$ inputs up to length $`65{,}535`$ for the required run. The countdown and a literal implementation fetching each label and returning gave the following results. The first column counts slots after group zero.

| Slots | Countdown cells visited | Countdown moves | With list and returns |
|---:|---:|---:|---:|
| 56 | 7 | 218 | 4,082 |
| 120 | 8 | 472 | 16,672 |
| 248 | 9 | 982 | 66,702 |
| 504 | 10 | 2,004 | 265,596 |
| 1,016 | 11 | 4,050 | 1,057,642 |
| 2,040 | 12 | 8,144 | 4,216,664 |

The simulator checks its exact travel against the countdown plus the sum of round trips. These finite masks are seeded examples. The hard sequence is existential. Run from the checkout root with assertions enabled. I used Python 3.14.0.

```sh
R=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27
D=$R/tickets/sb-live-copy
P=38a2dc25d62a7f89a242b1139c44d5477467b454
git diff --exit-code "$P" -- "$R/tickets/sb-correction/check.py"
python3 -B "$D/layouts.py"
python3 -B "$D/motion.py"
F="$PWD/$D/LiveCopy.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
  "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F")
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
```
