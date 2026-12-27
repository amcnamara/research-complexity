# SCALE result on nonlinear observations

**Candidate for [scale](../../../../../../OBLIGATIONS.md).** The fixed-menu obstruction survives unrestricted wiring by polynomials of any fixed degree. Fix $`j`$ first and keep [the precise powers, floors, gates, machine and menu](transfer.md#claim-and-model). One law of YES tables works before any machine or menu. For each globally exact deterministic machine, the joint mass of matching paths with fewer than $`cNS`$ work moves from the three-quarter cut through halt is at most $`2^{-\Omega(sn)}`$. The constant can depend on the machine and $`j`$. This is a result about actual movement with a single verdict. Neither the number of matching calls nor the circuit sizes of the specified polynomials are bounded.

| Question | Answer and scope |
| --- | --- |
| What replaces the independent rows of an affine test? | [Equations (1)–(5)](transfer.md) use a cube fiber cap of $`2^{-7sn}`$. Compare each parity **with its own uniform-cube mean**. Fourier averaging pays only one sign error per point. The common input law counts seed multiplicities. |
| How fast may degree grow? | [The sum construction](transfer.md#a-shift-for-fixed-and-logarithmic-degree) handles $`d=\lfloor n/8\rfloor`$ simultaneously for all $`k\le d`$ using a published theorem. The [grid walk (6)](walk.md) gives a separate law for $`k\le c_j\sqrt{S/s}/n`$ using a 2026 preprint. It costs $`O_j(d^2sn^2)`$ gates per shift table at degree ceiling $`d`$. |
| How much can a machine repeat? | [Equations (17) and (18)](choices.md) require many distinct words even without a menu. In the [stronger menu result](choices.md#combining-17-with-the-fixed-menu) the extra budget $`c'S/s`$ counts only **distinct** unmatched words in the weighted class outside a polynomial library. |
| Where does the probability argument fail? | [Equations (11)–(16)](collapse.md) give the asymptotic degree $`(4j+3+o(1))S`$ for one admissible map constant on **every** YES tail. At unrestricted degree even an exactly uniform cube output can have this defect. A menu of translates can cover all exposed words. No fast exact decision procedure follows. |
| What does adaptive selection cost? | [Equation (19)](choices.md#information-about-the-independent-shift-in-selected-descriptions) charges conditional information about the shift in terms of the **joint** output min-entropy on the uniform cube. It makes no assertion that the machine constructs the chosen explanations. |

The degree bounds address different quantifiers. Between the guaranteed range and the constant-map obstruction the critical degree for the joint probability estimate is open. The movement question at those degrees remains open as well. In particular the high-degree example defeats the pattern exclusion for every possible source law, even if the exact machine has no use for the matching words.

## What the proof pays for

* The prefix is free. The first deterministic step is obtaining one common old state, work tape, head and pending query before the first tail symbol. The [guess-and-verify machine](../../../../../../LITERATURE.md#what-the-recent-preprints-already-claim) can have different guesses there for different continuations. The proof has no free bound for that union.
* Only real displacements pay for slab crossings. An input pause leaves a visible symbol that must still match. Internal submissions replay wholly inside a visit. Named queries use one invisible append-only buffer, no signal before submission, erasure, and a stateless answer with either polarity. The splice has to preserve the actual replies, including after the marker. No reset or intermediate answer is required. The [alternating example](../../../../../../BASELINE.md) shows why counting cuts could not replace this charge.
* Conditional on the shift, any fixed small collection of row values has the exact product law. Conditional on the row seed, the independent shift controls the tests. The two failure estimates are added on the original space. Conditioning on an observed reply or an adaptively chosen test before evaluating its probability would invalidate the comparison. Each menu has its own exceptional event.
* The proof counts circuits for every possible draw. The circuit may hardwire the draw and the retained rounding corrections. Exact decision on **all** raw inputs ensures that every accepting splice is in the source catalogue even off the law or the time budget. No claim of an efficient refuter that identifies a hard instance for a given machine is used.
* For this schedule $`1+\mu-2\mu=\sigma/2\gt0`$. Thus even a fixed multiple of $`N^{2\mu}`$ in the proposed bill is too small on appreciable matching mass. That bill assumes an additional price per call, with no theorem composing two independently positioned work heads at that price. The basic movement claim uses only the first term. In [the program comparison](../../../../../../STATE.md) the time gain here is $`\mu`$ at $`\mu\ge7/8`$. It remains a fixed power of the source threshold, insufficient for the general scale obligation.

## Receiving the adaptive prediction

The [09:15 comparison](../../reports/2026-12-27-091544-choices.md) at `b8b8b3b4a0b3fd0147b221f07893de26c60c7225` predicts that exposed calls are necessary at a proposed power saving, and charges the rank supplied by selected affine explanations. This ticket strengthens the first assertion to distinct exposed words in $`\mathcal H`$ outside any polynomial library fixed given the shift. For the second assertion (19) allows nonlinear maps, selected jointly on an event and measured on the same uniform cube point. In the affine case the joint min-entropy equals stacked rank.

The first missing implication is from a large family of **actual distinct words** to sufficiently independent measurements of the tail or an unavoidable cost of selecting them. Even a set of positive words varying with $`\Omega(Sn)`$ bits of entropy can share one measured projection and one offset. The [example](choices.md#the-first-missing-premise) separates these properties without assuming a machine issues that set. A distinct next test would be to examine the fragments that differ between those words. Can one simultaneously preserve many shared fragments at the price of a common description while charging only the distinct continuations that affect the reply? A successful test would have to use the actual writing intervals. Counting distinct words or independent descriptions alone cannot supply that price.

## Source checks and attribution

* [Viola, Definition 1 and Theorem 2, pp. 2–3 of 15 April 2009](https://www.khoury.northeastern.edu/home/viola/papers/d.pdf#page=2) give the binary sign error $`16\varepsilon^{1/2^{d-1}}`$ with $`d`$ independent copies. This explicit dependence permits direct substitution for each length. See the [journal record](https://doi.org/10.1007/s00037-009-0273-5). [AGHP, Construction 3 and Proposition 3](https://www.math.tau.ac.il/~nogaa/PDFS/aghp4.pdf#page=10) give each copy. The [earlier repository use](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/low-degree-source-seeds.md#L7-L10) also uses this theorem, at inverse polynomial precision for fixed degree. Here the observation is a vector, precision is exponentially small in $`sn`$, and every draw must meet a gate budget. [Lovett and Tzur, TR09-088](https://eccc.weizmann.ac.il/report/2009/088/download/) give failures with too few independent summands. That comparison alone puts no ceiling on the degree for other laws.
* [Chattopadhyay et al., v2, Corollary 4.2, p. 17](https://arxiv.org/pdf/2609.28839v2#page=17) bound signed Fourier levels by $`(16d)^i`$. This is the additional external premise for the longer range. [Cohen, TR26-243, Proposition 3.1 and §4](https://eccc.weizmann.ac.il/report/2026/243/download/) and [Hatami and Hoza, TR23-019, §5.1](https://eccc.weizmann.ac.il/report/2023/019/download/) motivate the walk. The survey numbering in [the proof](walk.md#external-input-and-relation-to-earlier-walks) refers to that manuscript. The distinction here is the cost to compute **one requested bit** for each fixed draw. The grid floor preserves the mixture of restrictions and a bounded list of final corrections keeps every outcome small. The [CSLib Frontier declaration on cancellation](https://www.cslib.io/cslib-frontier/CslibFrontier/Probability/Fooling/CohenPolyPRG/FourierCancellation.html) is related independent coverage. It was neither imported nor replayed.
* [The earlier packet argument](../tape-scale-stream/travel.md) at `f8d6801feb03ac658231f08659784d708477d615` builds on [Khanukov v1.0.1](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/paper.tex#L59-L124) and [Thistlethwaite's polynomial evaluation](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L215-L243). [Ballet et al., v2, Corollary 8.10](https://arxiv.org/pdf/1906.07456v2#page=31) supplies the eventual binary multiplication rank bound $`8b`$ at dimension $`b`$ used both for the old source and for the walk. The [affine grouped replay](../tape-scale-affine/movement.md) at `be90b8b1520965cb5089e817bb0e3b55fd216cbe` supplies the movement step of (2). The extension in (17) adds whole-word weighted approximation, exact majority descriptions and a charge for owners with many intervals. The [weighted majority method](https://www.schapire.net/papers/FreundSc96b.pdf) itself is classical.
* [CHMY, STACS 2021, Theorem 16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=11) considers arbitrary oracles on $`N^{o(1)}`$-length queries and allows bounded error. Here $`M=\Theta(N^\alpha)`$ with $`\alpha\gt0`$ fixed, the oracle is specified, and the machine is exact. See [the previous model check](../tape-scale-queries/verification.md) at `69e938735126c4e58ee2eac0151020e14805ebc2`. The numbering is for the conference version.
* The sparse synthesis used for (12) is consistent with Lupanov's fixed-weight result as reported by [Korshunov, §2.4(5)](https://www.mathnet.ru/eng/rm9459). The 1965 original was not checked. The proof here counts the stated basis directly. The [rank and bias comparison](collapse.md#rank-on-a-subset) uses elementary interpolation and a second moment on a prescribed vanishing space. See [Alon, Ben-Eliezer and Krivelevich](https://www.math.tau.ac.il/~krivelev/biased.pdf) on sample sizes and [Moran and Rashtchian, v3](https://arxiv.org/pdf/1511.08245v3) on Hilbert functions.

The program and historical searches covered nonlinear and affine tests, small bias, finite walks, oracle queries, adaptive choices, majority and sparse synthesis. Some historical vector indexes were stale. The academic graph reported S2AG CS v2 of 10 November 2026 with citing years from 2020, Crossref to arXiv from July 2026 and arXiv metadata through 25 December 2026. Incoming and outgoing counts in that snapshot included 34 and 0 for Viola's journal DOI, 3 and 32 for arXiv `2609.28839`, 3 and 21 for Cohen's title, 4 and 0 for the Alon et al. conference DOI, 5 and 0 for arXiv `1511.08245` and 0 and 0 for Korshunov's survey DOI. Some editions and subsequent corrections may be missing. **Priority remains open.** Neither these counts nor the internal tests constitute independent review.

## Verification and reproducibility

Run from the checkout root with the pinned Lean environment. The mathlib revision used here was `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
D=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-scale-nonlinear
python3 -B "$D/replay.py"
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
(
  root="$PWD/$D"
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Atoms Grid Collapse Majority Intervals
  do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j 2 "$root/$file.lean" || exit 1
  done
)
```

Lean 4.19.0 checked the five files. All thirteen printed declarations used only `propext`, `Classical.choice` and `Quot.sound`.

| File | Checked implication |
| --- | --- |
| [Atoms.lean](Atoms.lean) | Inversion, expansion and comparison of one atom from all nonempty sign comparisons for two finite laws of equal mass. |
| [Grid.lean](Grid.lean) | The square root inequality, the step with a mesh error, its iteration, and the finite count of outcomes with too many flips given the joint flip estimates. |
| [Collapse.lean](Collapse.lean) | Translation averaging given an intersection cap, and the exact second moment given the pairing on separated classes. |
| [Majority.lean](Majority.lean) | Total cost after weight updates and existence of a majority representation from the weighted approximation hypothesis. |
| [Intervals.lean](Intervals.lean) | Number of charged incidences and maximum changes of the selected extension index from per-owner boundary counts. |

[The exact Python tests](replay.py) passed. They include 5,385 grid states, all 512 paths of a three-step four-coordinate walk, 2,048 quadratic signs and 128 translated output atoms. The rank test covers all 65,536 subsets of the four-bit cube. Its example has 64 vanishing forms, 12 classes and 2,646 ordered pairs passing the bias and fiber filters. The sparse reconstruction has 17,920 collision-free and 18,040 patched cases. The weighting test accepted 6,720 allowed single-error histories. The grouping example had 77,500 good colorings out of 78,125. All 292,000 interval cases passed, with and without an initial fixed prefix. The powers were tested up to $`j=256`$.

These are finite checks. The analytic inputs, field circuits, interpolation and synthesis arguments, lift to the walk by restrictions, packet construction and tape replay, asymptotics and conditional information argument are mathematical premises or hand proofs. There is no end-to-end Lean theorem or independent verdict for this result.
