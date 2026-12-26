# Verification and handback

**Outcome for reuse is candidate.** The shared-history question has a positive answer subject to [the earlier rectangular induction](https://github.com/amcnamara/research-complexity/blob/38a541e1a396e5333806aa8996eca30b150e023b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-decode/induction.md#induction-statement). Use [history.md](history.md) for this inference. Its witnesses are the same paid observation vector at every nonfinal reply and the current top of the ideal, separately for each fixed draw. Joint changes cost one logarithmic term over the entire computation. The proof allows exponentially many different observation vectors. [Controls](controls.md) give the bins construction, the failure of the maximum private change count and the distinction between a promise, its closures and signed interblock wires.

**Separate review target.** The [width construction](rank.md), [single output](one.md) and [redesign bound](observe.md) need only the [reviewed Hall comparison](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md) as a hardness premise. In particular take the following statement without the decoder induction. At all large $N$ with $`p=\lfloor\log_2\log_2 N\rfloor`$, a total **nonmonotone** bit on $N$ essential inputs has a quadratic circuit with $p$ NOTs, while every circuit with fewer has superpolynomial size. The bit has at most one fall on each chain. Under every positive input substitution giving an increasing result, the answer uses a single positive cut of the original construction or is constant, plus the cost of the substitution. This statement exploits all three conditions together. The base cost of a Hall comparison and the separation between large unrestricted and small positive rank cuts are different claims.

For independent review I would test these two places first.

1. In the decoder proof, the history marker is applied to every exit. Compare the actual next board with the injection test **on the full ideal**, before fixing the later rows. Check that the panel comparison is used only after those rows have been fixed, and that pointwise success is averaged on draw-independent boards. The stage claim still requires verification of the previous generalization to rectangles and internal answers.
2. In the width proof, let a proposed replacement vector or rank read *all* certificate wires. Freeze them at the two embeddings for each fixed outer board separately. Only the intervening section must be one circuit on the outer board. Check why full use of the available changes pins opposite corner vectors, while any shortage of scalar span pins opposite sides of a positive cut. Verify that comparable odd lengths coincide. An increasing-output analogue or a randomized lower bound for the single-output example has not been established.

## Ordinary matching cost

For both the clips and the short ordinary rank one only needs an ordinary polynomial-size matching circuit. Start with the empty matching and unroll as many augmentations as there are rows. From unmatched rows run breadth-first search on unused edges directed toward the columns and on matched edges directed back. If an unmatched column is reached, reverse the matched status of edges along a shortest such path. Resolve ties by the first eligible predecessor. At a failed search no larger matching exists, since the symmetric difference with a larger matching would contain an alternating path with both endpoints unmatched in the current matching. Each search uses at most twice the side length in rounds, polynomially many incidences, and polynomial-size Boolean tests to record distances, choose first witnesses and trace the path. If no path exists, leave the state unchanged in all further rounds. This gives a binary ordinary circuit, including all sign costs, before the indicated conversions. In the rank construction those signs are allowed. In the singleton clips only weight-layer signs are used.

## Executable controls

Run `python3 -B replay.py` here. With Python 3.14.0 the output was

```text
maps, admissible pairs, nonglobal pairs (400, 30031, 22031)
potential sequences, tight (3003, 33)
valid yes and no certificates (384, 288)
switch pairs, child pair counts (52, [6, 18, 48, 120])
boards times bin counts 5120
distinct observations, changes (926, 2)
```

* On three bits enumerate every pair of increasing bits and every candidate message truth table. Check equality markers and all locally increasing messages on each ideal. Count the assignments of maps and messages, including the strictly larger class admitted by the local test.
* Check every length-six sequence of decreasing or equal potentials at three history positions and three word values. Test (4) with the actual number of changes. Check all yes and no certificate tests independently on all boards of side three and shape two.
* Compute the exact reachable comparable pairs of switch states at side two and shape one by propagation on the twelve-bit cube. Take independent products with both child pair sets through depth four. Check the ordinary optimum rank on these comparisons, odd-length rigidity, the projection cut, odd thresholds, prefix lifts and the proposed chain lengths. The pair computation does not itself concatenate independently witnessed comparisons.
* Use a signed expression selecting the first present permutation, then test the private signs and every bin count with all binary merges on all three-by-three boards. Test the padded vector on twelve bits by propagating longest chain lengths.

These small cases test identities and controls. They supply no asymptotic lower bound.

## Lean coverage

Use Lean 4.19.0 with mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. From the mathlib project run `lake env lean -t0 -DwarningAsError=true /absolute/path/to/History.lean`. [History.lean](History.lean) compiled with the following `#print axioms` results. In the table P means `propext`, Q means `Quot.sound` and C means `Classical.choice`.

| Theorems | Scope | Axioms |
|---|---|---|
| `markerEq`, `clipMono` | The equality test below the top and monotonicity of the clipped message | P Q |
| `step`, `markBound` | One comparison with a possible reset, then the whole count from ordered potentials | P Q for the step, P Q C for the sum |
| `widthStep`, `heightStep` | The two section contradictions given hardness, inheritance and the relevant section bounds | P Q C |
| `Phase.parentCorners`, `Phase.parentOrder` | Parent ordinary rank at endpoints and ordered pairs under the five cases and their compatibility conditions | P Q C |
| `exposes`, `oddStep` | An odd length exposes a child, then the inductive implication for comparable odd lengths | P Q |
| `zeroInterval`, `projection` | Zeros on a chain and the increasing substitution cut from equality of comparable zero lengths | none for the interval, P Q C for projection |

The gate constructions, the actual Hall and probability arguments, the connection from Boolean certificates to the Lean hypotheses and the circuit-size comparisons remain hand proofs.

## Related results and attribution

* [Markov, 1958](https://doi.org/10.1145/320941.320945) gives the unrestricted inversion count for systems. [Amireddy, Jayasurya and Sarma, Theorems 4.2, 4.3 and 5.1](https://arxiv.org/pdf/2301.00136#page=16) relate alternation, monotone queries and inversion. Their [section 8.2](https://arxiv.org/pdf/2301.00136#page=25) discusses query restrictions. Our comparison fixes the family and counts small positive queries in addition to intrinsic alternation. It does not give a class separation at logarithmic depth.
* [Fathi, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) supplies the positive transcript cuts. [Theorem 73 and Corollary 74](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=73) expose a costly comparison under simultaneous agreement on exterior edits. [Theorem 83](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=78) forces prescribed excess in a setting with a long sequence of forced falls. The construction here nests two certificate-selected copies at each step within a **single** function. No agreement across edits is required. The hard interval for each child is inherited in a separate subcube, so scalar spans add across the shared section while each chain sees at most one child exposure. The 245-page PDF consulted has SHA-256 `45d5ef2ff93d7d3ee5ed7b8c8db35dd3ceea352d321aad378d9ee7d0eec6236c`.
* [Kardeş, v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) gives the weight clip principle. [Section 6](https://arxiv.org/pdf/2612.00464v1#page=11) uses a forced parity segment and treats the boundary near the general inversion budget. Here alternation is two, and the prescribed affordable budget can be far smaller than the general one. No implication at that boundary follows. [Sheshadri, v2, Theorem 17](https://arxiv.org/pdf/2608.07611v2#page=30) uses independent blocks in a randomized comparison. The claim with randomized draws here concerns the restricted decoder model. The comparisons for redesigned histories and scalar cuts are deterministic.

I consulted the shared lexical and semantic program and paper index for observation histories, inversion, low alternation, positive ranks and monotone queries. I also checked citation neighborhoods in both directions for Markov, Kardeş and the monotone query paper, checking the latter under both [the proceedings DOI](https://doi.org/10.1007/978-3-030-58150-3_23) and arXiv identifier `2301.00136`. The theorem numbering refers to the preprint. I also used the primary texts above and related web results. Local metadata extends through 25 December 2026 for arXiv, 10 November 2026 for S2AG computer science and July 2026 for the Crossref to arXiv source. The Kardeş preprint lacked a resolved S2AG citation node. Priority remains open. The earlier decoder evidence and the Hall review are pinned in the proofs. No external sparse-host hypothesis is used.
