# Edit test, verification and scope

**Candidate for [update](../../../../../../OBLIGATIONS.md).** [The proof](edits.md) gives one law with a genuine NO within $33Z$ on every original planted seed. For every fixed exact deterministic decider and all large lengths, outside original mass $`2^{-\Omega(H)}`$ the two individual executions satisfy the table. Here $`N=2^n`$, $`B=N/2`$, $`S=\lfloor N^\mu\rfloor`$ at fixed rational $`0\lt\mu\lt1/8`$, $`Z=S\lceil\log_2 S\rceil`$ and $H$ is the maximal-schedule interval length in the proof.

| Conditions | Guaranteed on each verdict |
|---|---|
| Unrestricted preparation charged through the zero half | $`\Omega(B\sqrt S)`$ work moves **in addition** from the cut |
| YES read to arrival at most $AB$ moves with fixed $A$ | $`\Omega(B)`$ distinct common work sites actually edited later, in disjoint bounded blocks with common marker differences and $`\Omega(H)`$ crossings on every incident edge |
| YES read $`P^+\lt R`$, $`a=1+\lfloor P^+/B\rfloor`$, $`\ell=\lceil\log_2(2a)\rceil`$ | $`\Omega(B/a)`$ distinct later edited sites within $`O(a)`$ of marker differences, $`\Omega(B/(a\ell))`$ injective matches, $`\Omega(BH)`$ later old-edge moves |

Differences use the actual tape just after the zero half. A post-arrival restoration counts, including one made while stationary. One edit site may have many departures, and neither edits nor summed differences can be added to a movement bound as extra time. The [control](spacing.md) separates the two sets of sites on both verdicts, and makes the order of the allowed distance sharp for growing load. It allows unlimited preparation and decision time. It leaves the optimum **counts** at growing load open.

### Two checks on the proof

1. **One mark controls both costs.** The grid is chosen on reading data only. The choice of two cheap edges can subsequently depend on the return. When the edge test fails those edges enclose every central advance and permit a cropped read. When the score test fails the whole tile is read and the clipped exterior uses the cheaper description per block. All marked tiles are kept intact on every mixture. Their combined original advance weight forces the clipped motion bill directly. There is no comparison of two laws, no choice of edits after selecting one machine, and no need to infer that a long sweep by itself causes changes.
2. **An exact image at the handoff.** The edited cells can move to new offsets on a donor block. Their final symbols in rank order identify the replayed physical image with the donor's own image. Only then is the common sparse snapshot applied. For a five-cell negative control in [replay.py](replay.py), use baseline `00111`, reference marker `02110` and donor marker `00210`. A mode entering from the left replaces the 2 by its mode bit, zero for the reference's first visit, one for the donor's. Both finish at `00110`. The starting edited symbol, empty flags and nonediting gap tables agree. Each block has two initial differences and one edited site. Add a single outside difference erased after repeated complete traversals. The local stop at one difference then falls outside the block. Without the ordered final symbols the reference calls on the donor produce `00010` with matching exits, an incorrect image for handoff. This defeats omission in this replay rule. It does not preclude other codes.

### Provenance

Pins refer to this [run](../../). Existing reviews apply only to their named claims.

* [SOURCE's exchange](../tape2-source-pairs/joint.md) and [tradeoff](../tape2-source-pairs/trade.md) at `00a6203de16fc16c67f955a248179fc6786e8963` provide the source calculation, original-law count, conditioning on side coordinates, and product against the catalogue. [MOTION density](../tape2-motion-density/density.md) and [persistence](../tape2-motion-density/persistence.md) at `88b02dc751164c35f1865fda3d3afd40f1f328b7` give the adaptive widths and common law for retained sites and actual movement. The [supervisor assessment](../../reports/density-review.md) at `cba1aaf94581f6a76264ad031c706c947e0e0b48` checks the earlier two-target version. There could still be no edits on the locations of the selected departures.
* The [weighted return](../../reports/weighted-returns.md) at `fe7179d28968a451b208a3bdc72169903355d5ed` protects original advances and uses cheap bands in both phases. The [separate handoff](../../reports/2026-12-27-172733-local-stops.md) at `a4a4a133dd9824b8bcca3c8596683e0584f2b48c` allows different local stops.
* [PREFIX](../tape2-prefix/result.md) at `2314ea47bf190742ada296cf53fb3d2025854276` gives the ordered edited sites and finite gap tables. [MOTION](../tape2-motion/access.md) at `f81b2e9aa778c0aaf1a389262361f95bb6c2efb2` uses scattered unedited blocks. [PREFIX return](../tape2-prefix-compress/return.md) and [its timing refinement](../tape2-prefix-compress/timing.md) at `f764294eae518ddf7e41a07f1ed1dfafe218ddff` give short blocks for accepting guarded continuations, with a sparse stop using exact exterior symbols there. I used both notes. The [further rectangle](../tape2-prefix-rectangle/decision.md) at `eeed212cfc088cb522b38cfd427e1ff536533cb7`, read after submitting the proof, has machine-dependent input edits and retained-site departures on many guarded completions. Here the work-symbol edits themselves are common across both labels of a preselected law. The new step combines the two-sided block score, final edited symbols, and advance weights with load-dependent width.
* [SOURCE's family obstruction](../tape2-source-folds/separation.md) at `9052aef181ea0b6a82273c66452fa5a5f94412b2` concerns common stopped records at fixed fractions of $BZ$. [The balancing comparison](../tape2-source-balance/checks.md) at `b415faa927c32b52cf0daea514b0f783e55312d8` tests independently replaceable factors at larger general read budgets. This proof keeps $`BH=o(BZ)`$ as the conditional move horizon and the original unconditional time order.

### External comparison

[Carton and Dartois, section 2.2](https://arxiv.org/pdf/2103.15651#page=5) describe the four entry and exit behaviors of a word for a two-way automaton. Here a gap table takes precisely finite exits before any change, with the input permanently at its marker. Variable-width gaps are usable repeatedly because no further observation can reveal how long an internal call took. A fixed entry need not lead to the same state sequence, duration or head coordinates on the two layouts.

[Thistlethwaite, section 3, product lemma](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L116-L142) interleaves donors in accepted windows. [Khanukov, sections 3 and 4](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L83-L130) gives compatibility with holding input and counting under the original law. Their total-time conclusions do not by themselves give common later edits on actual opposite verdicts. The current argument uses deterministic replay of an incomplete computation on a NO, plus the finite YES catalogue. It does not require the selected negative to have a known short certificate, nor does it show how to sample the law efficiently.

I searched the shared programs index for unchanged blocks, edits, stationary passages and MCSP, the public index semantically for two-way automata and transition monoids, the formal frontier index, local scholar records and current public sources. I sampled both citation directions for [Carton and Dartois](https://doi.org/10.4230/LIPIcs.CSL.2015.160) under both the arXiv and publication identifiers and for the [CHMY journal version](https://doi.org/10.1007/s00224-022-10113-9), in addition to [the prior search for the same marginal](../tape2-motion-density/checks.md#external-comparison). Local coverage reported S2AG CS v2 dated 2026-11-10 with citing years since 2020 and abstracts since 2018, Crossref to arXiv dated 2026-07, and arXiv metadata through 2026-12-25. The semantic DOI vectors were flagged stale. The local graph has no resolved citation neighborhoods for [25138444](https://doi.org/10.5281/zenodo.25138444) or [25208675](https://doi.org/10.5281/zenodo.25208675). I checked the authors' pinned text directly. Recent work and alternate editions can be missing. Priority is open.

### Reproduction

From the checkout root use Python 3.12 or later, the repository's Lean 4.19.0 toolchain, and the bundled math tests.

```sh
run=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27
tk=$run/tickets
d=$tk/tape2-motion-edits
python3 -B "$d/replay.py"
python3 -B "$d/verify.py"
for file in Gap Score; do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file.lean")
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [Gap.lean](Gap.lean) proves replay and exact handoff for traces indexed by edited cells and immutable gap slots, allowing distinct donor calls. Existence of passages, physical adjacency and the projection of a concrete run onto these slots are part of the hand argument. [Score.lean](Score.lean) proves the three charging inequalities and the combined price under the two local bounds. Both pass with trust zero and warnings as errors. Printed dependencies are among `propext`, `Quot.sound` and `Classical.choice`.
* [replay.py](replay.py) enumerates 53,248 complete call histories on six-cell words. Its 106,496 substitutions include 20,520 relocations, 3,312 handoffs with relocation, 9,148 duration changes and 17,188 cases with restoration. Omitting tables produced 19,929 failures in the weakened test. The five-cell test above isolates the final symbol list.
* [verify.py](verify.py) checks 16,640 cut and endpoint choices, 102,570 triples of block counts and 2,466 nonzero scans on prepared templates. The integer tests cover 20 schedules, 74 indices counted across schedules and 666 observed loads including both sides of read and load boundaries. They sum the worst sampled per-index record prices and exclusions separately. These are finite diagnostics with explicit allowances for constants. They do not certify the asymptotic statements or simulate an MCSP decision.

For the integer diagnostic I used the larger admission test $`iG\le n j^2`$ in place of $`G\le\sqrt n`$ to avoid an empty list at the sampled lengths. This is also a valid variant of the argument. In (2) we have $`ib/H\le 4iG/(nj^4)\le4/j^2`$. This still gives a summable cost for partial and endpoint blocks. The other uses require only polynomial growth of $G$, $`h\to\infty`$ uniformly, and the same identities in (6). These hold under the enlarged filter. The main claim uses its stated filter.

I checked bytes against the pins above and reran `tape2-motion-density/{Density.lean,Adaptive.lean,verify.py}`, `tape2-prefix-compress/{Traffic.lean,regions.py}`, `reports/{WeightedReturn.lean,weighted_return.py,tile_stops.py,tile_routes.py,density_replay.py}` and `reports/TileStops.lean` with `tape2-motion/Return.lean`. Run the earlier files with the same flags, feeding `Return.lean` followed by `TileStops.lean` without the first import to Lean on standard input. These checks cover earlier local transfers and observers, including 28,672 separate-stop mixtures and 3,584 cases in the supervisor's adverse replay. They do not check all the new hypotheses together.

**Remaining decision.** The multi-reader exchange on real runs, alignment at independent sparse stops, choice of large constants, distributional estimates and full-domain spacing argument remain hand proofs. Test these before relying on the candidate. The unconditional exponent is still $`1+\mu/2+o(1)`$. Even the additional post-marker motion under the read cap has the same exponent. This does not yield the strict gap against arbitrary fixed simulator degree in the [program criterion](../../../../../../STATE.md). No class consequence follows.
