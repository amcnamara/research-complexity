# Verification and scope

**Status.** Candidate for the oracle obligation. Read the [basic separation](exact.md), [target count](targets.md), [space refinement](spacing.md) and [prior comparison](prior.md) together. The proof is relative to a single recursive membership oracle, with a variant retaining a double-exponential collapse. The claims have no external complexity assumption. They have not received an independent review here.

## What would break the inference?

* **One fixed source.** Earlier positive times mask later answers to inclusive queries. Arbitrarily many calls to the same target can locate its first time but recover no other accepting times from that threshold. Isolating the requested time by changing the finite control violates the finite-set premise of the [SYNTH comparison](https://github.com/amcnamara/research-complexity/blob/2d2007f1d19360a774cab8338d975a820f031717/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth/queries.md#which-queries-preserve-the-comparison).
* **Direct access.** A finite list of thresholds alone would leave ordinary membership probes uncontrolled. The proof charges every written bit, including rewrites after a reply. It counts first positive probes in distinct rows while allowing arbitrary additional adaptive calls. A model that keeps a long question available for editing and reissue at unit cost loses the stated factor of query length.
* **Recursive choice.** A bad transcript can use raw data at lengths far beyond its current block. All the intersections used to certify a positive child are finite computations. The slack estimate subtracts an unconditional tail bound for the omitted intersections. Simply choosing one good table at each width independently would lack this guarantee.
* **Scope.** The exact clock does not supply a reduction for an arbitrary logic or an ordinary separation of complexity classes. A proof that transferred unrestricted inclusive tractability to exact tractability would need an ingredient that fails for this shared membership access. The small-space promise and checked versions have different quantifiers.

## Reproduction from the repository root

```sh
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-exact
python3 -B "$d/checks.py"
python3 -B "$d/spacing.py"
(cd lean && "$HOME/.elan/bin/lean" -DwarningAsError=true "../$d/Counts.lean")
node graph/github_math.cjs "$d/exact.md" "$d/targets.md" "$d/prior.md" "$d/spacing.md" "$d/verification.md"
```

[Finite controls](checks.py), run with Python 3.14.0, gave the following counts.

| Control | Coverage |
|---|---|
| Simultaneous timer carries | 36 combinations of widths and depths |
| Tagged countdown with final stay | 2,046 tape traces, 8,184 totals with all four residues |
| Large-size arithmetic | 3,088 endpoint cases for widths 64 through 256, including storage and budget checks |
| Two rows, two slots, depth two | All 64 full adaptive trees, 1,024 table transcripts, 192 count inequalities allowing partial outputs |
| Grouping positive claims | 1,022 groups of bits through width nine, 349,524 mask pairs, 8,194 comparisons |
| Dictionary fields | 100,100 comparisons including zero and absent thresholds |

[Padding controls](spacing.py) checked 3,592 times for each of two schedules with 224 decreases of the outer width in each. The controls check arithmetic and small instances. They neither simulate the complete machines at large times nor compute the recursively chosen oracle. Testing width 64 is independent of the sufficiently large implementation constant $K$.

## Formal coverage

[Counts.lean](Counts.lean) passed on the pinned Lean 4.19.0 with warnings fatal. It imports `Std.Tactic`. The command prints the axioms of the following theorems.

* `ExactCount.counting` covers successful assignments of a list of adaptive trees, with arbitrary repeated probes and bounded abstentions. `ExactCount.successes` bounds any duplicate-free list of such assignments after clearing denominators. Take $`e=N-a`$ in the file, where $a$ is the minimum number predicted. Each fixed stream and fixed outside table give one tree of depth at most $Q$. Dividing the count by $`(2R)^N`$ gives equation (1). `ExactCount.inflation` proves the factor-four estimate for positive even $R$.
* `ExactClock.clock` and `ExactClock.spacedClock` verify the arithmetic from the recursive digit and trailing-zero counts. `ExactClock.increasing` proves strict increase of the uncompensated delay. `ExactClock.uniqueRow` proves that nonmonotone padding cannot merge rows.
* The printed dependencies are `propext` and `Quot.sound`, plus `Classical.choice` for `counting`, `successes` and `uniqueRow`. No proof placeholders occur.

The translation from actual oracle runs to bounded trees, scheduling on a finite transition table, tape usage, threshold simulation, infinite recursive construction, asymptotics and comparisons to previous results are hand arguments.

## Attribution and discovery limits

* [Allender's Theorem 1](https://people.cs.rutgers.edu/~allender/papers/mst.upsep.pdf#page=9) is the closest oracle precedent found. The [qualitative deduction](prior.md#what-follows-already) explains why the unrestricted distinction by itself is insufficient as a novelty claim. The additional results concern a charged exact clock, many hard inputs at **every** large width, a computable linear-time inclusive bound per description and the number of additional targets.
* [Chen and Flum, section 8, Theorem 6 and Proposition 9](https://shelah.logic.at/files/95653/953.pdf#page=283) enumerate possible threshold tables in an argument about producing witnesses with bounded parameters. Here a decision reduction may still probe raw words and choose targets adaptively. The count measures how many descriptions its true runs use in a block. [Chen, Müller and Yokoyama, section 3.2](https://doi.org/10.1017/jsl.2024.44) give the exact-time characterization as Theorem 3.9 and use equation (2) for the binary encoding. The [preprint](https://arxiv.org/pdf/2211.06121#page=10) numbers the theorem 3.7. Their separate space comparison is discussed in [the logarithmic control](spacing.md#the-other-side).
* [Drucker, Theorems 1.1 and 1.4](https://arxiv.org/pdf/1005.0644#page=4) treats direct products and the number of correct outputs. Here an output may choose its abstentions but can make no errors among its predictions. The explicit dependence on the payload range comes from counting first hits. Compare [Bennett and Gill](https://doi.org/10.1137/0210008) on random oracles. We construct a particular recursive table and fill in dependent summaries. [Egidy, section 3](https://arxiv.org/pdf/2602.02294) combines oracles under sparsity conditions. We make no sparsity assumption about the resulting membership set.

The search used the shared program index, local semantic search, public academic records and primary texts. Terms included exact and inclusive parameterized halting, finite targets, upward separation, exponential classes, proof systems and direct products. The local sources covered S2AG CS v2 dated 2026-11-10 with restricted citing years and abstracts, Crossref to arXiv dated 2026-07 and arXiv snapshot 316 with metadata through 2026-12-25. References and citations were checked under the journal and preliminary Allender identifiers, the published and preprint halting and direct-product records, and related oracle papers. Some older identifiers have empty local reference lists, the semantic index can lag, and versions can differ. Priority of the quantitative results remains open.

A useful independent test would audit the two stream budgets and the exact paid countdown separately, then try to invalidate the padding conversion by varying the cap on nonselected widths. This would address the current claim without presupposing a transfer to ordinary machines.
