# One late selector on common positive inputs

**REUSE · candidate.** The charge holds on the requested common positives and survives a logarithmic intersection excess of $`\delta m/d`$ for every fixed $`0\le\delta\lt1`$. For every fixed $`\delta\gt2`$ an enlarged language defeats that conclusion. The scale $`m/d`$ is tight up to constants. The natural packed circuit tables permit a fast path on all of these common positives.

## Scope and result

Use $`m=2^d`$, $`d\ge1`$, the header $`1^m0`$, data $`D=x_0z_0\cdots x_{m-1}z_{m-1}\,y`$ and one final selector. At zero check $`x=y`$. At one check $`z_i=y_{\pi(i)}`$ for all $`i`$, where $`\pi`$ rotates the $`d`$-bit index left once. Reject malformed inputs. Draw uniform $`y`$ and use both copies as prescribed. **Every sampled input accepts at both selectors.** The same result holds for arbitrary two acceptance sets on the data containing all these common positives with intersection size at most $`2^{m+\delta m/d}`$.

For one fixed exact deterministic machine, a separate pausable one-way input, one local work head and one answer at halt, allow arbitrary common preparation through the delimiter. Let $`M_b`$ count work moves thereafter through halt, including marker work. For all sufficiently large lengths in scope and a fixed positive constant $`a_{M,\delta}`$,

```math
\Pr\left[\max_b M_b\lt a_{M,\delta}\frac{m^2}{d\log_2(2d)}\right]
\le 2^{-(1-\delta)m/(8d)} .
```

| Evidence | Decision |
|---|---|
| [Paired proof](joint.md) · `ea0caaf1ab7d77ea19caa073eac872b9ab2ddfa3` | Use one donor per advance label on both completed runs. The product of the projections lands in the **intersection**. The two exact individual sets each have $`2^{2m}`$ elements. |
| [Early and guessed selectors](controls.md) · `a42a8e2dbc751f9c9f127fd2d8f10c0b9559f7be` | From blank, either an early bit or a single verified guess costs $`O(m\log m)`$ on the strict format, optimal on almost all common positives. The even-header extension takes linear time. |
| [Upper tolerance test](groups.md) · `4b0cf35b972c3de528b971adb40dcd062a99225f` | Dropping at most $`\delta m/d`$ shuffled comparisons for $`\delta\gt2`$ allows $`O(1+N^{2-\alpha})`$ total deterministic time for some $`\alpha\gt0`$ on all inputs of actual length $`N`$. |
| [Actual final entry of a truth table](tables.md) · same revision | At $`S\ge n^2`$, $`S\log S=o(2^n)`$, the indicated packing has $`m=\Theta(S\log S)`$ fresh bits. Both last entries are possible. Typical fixed prefixes have log intersection excess $`\Theta(S\log\log S)`$. A deterministic exact continuation can take $`O(m^{2-\alpha})`$ steps on every common seed after free preparation. |

At a fixed work-tape offset, many first-word advances on one tile justify the price of a snapshot **only there**. Otherwise the random low-bit replacement after rotation makes endpoints independent after $`d`$ steps. The interleaving charges differences between the owners of $`x_i`$ and $`z_i`$. This forces either physical crossings or many seed coordinates exposed in distinct labels. On any fixed class of paired records, the double cover bound retains the full gain of one bit per such coordinate at twice the seed deficiency. Summing over offsets prices the two actual runs together and therefore one of them. A certified guess can select different pre-selector histories.

## Checks and failure tests

From the ticket directory run

```sh
python3 -B formal.py
python3 -B replay.py
python3 -B controls.py
python3 -B groups.py
```

* [Projection.lean](Projection.lean) proves the finite two-observation cover lemma. [formal.py](formal.py) checks the sibling mathlib revision and runs Lean 4.19.0. The only listed axioms are `propext`, `Classical.choice` and `Quot.sound`. The [projection section](joint.md#count-coordinates-once-per-label) explains the application. The supervisor separately reported 5,308,470 two-color checks. Neither check establishes machine replay.
* [replay.py](replay.py) exercises adaptive paused crossings, changed durations, post-marker work and tile snapshots on a prepared local toy machine at $`m=8`$. Its zero branch accepts, and its one branch checks the first interleaved pair for equality. All common seeds qualify. It checks 6,183 record classes across nine widths, then replays 40,480 pairs from two donors per nonsingleton class. There are 9,374 light and 19,764 heavy mixed trials off the seed family, all accepted on both paths. Among off-family trials, 1,584 put the snapshot on a crossing step and 23,997 change duration from the first donor. Counts are trials across offsets and widths.
* The second control in that script copies the data during a rightward sweep. On return it checks $`x_3=y_3`$ or $`z_6=y_5`$. At width four, the zero seed and a seed changing coordinate three or five agree on the unaffected selector record. A mix passing that check can fail the other. At width 32, dropping the snapshot while retaining the cut and both other records allows the same failure. These four tests show why the proposed replay needs both records and the contents at a donor change.
* [controls.py](controls.py) tests both header conventions, with early and guessed bits. [groups.py](groups.py) checks 65,792 membership cases, six scaled layouts, and 5,588,992 symbolic table addresses across both selectors. Details and limitations appear with the proofs. All general machine simulations, asymptotic estimates and circuit bounds are hand arguments. This is a candidate without an independent review verdict.

## Comparison and next decision

* [Maass, Transactions AMS 292 (1985), Theorem 4.1](https://igi-web.tugraz.at/PDF/25.pdf#page=18) already separates deterministic and nondeterministic time in this one-work-tape model using a guessed defect in the complement of his language. Here the only choice is one checked bit, both paths accept on every sampled seed and the result permits enlargement controlled only on the intersection.
* [Thistlethwaite, simultaneous splice and information bound](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L97-L173) and [Khanukov v1.0.2, task donors and counting](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L57-L113) already use independent substitutions against a catalogue. Here the same donors preserve two whole paths with different final bits. Chronological crossing counts and exposed symbols permit different visit lengths. The [one-bit parity predecessor](../tape-reuse-bit/result.md) at `bfc15c7227a835e79cdadb4de12f96718a9d9bff` used signs on two independent words. That distribution and its cancellation argument do not supply this common-input count.
* The uniform cover inequality, active-tile duplication and minimizer estimate are credited in the individual proofs. Searches covered the shared semantic index, one-way and off-line tape machines, projection and cover inequalities, and shuffle and minimizer terminology. Offline metadata used S2AG CS v2 of 10 November 2026, arXiv release 316 through 25 December, and Crossref-to-arXiv of July 2026. Citation searches included the Maass conference version, Pighizzini, the MCSP journal result, Bollobás–Thomason and Golan–Shur. Some local vectors were stale and reference lists incomplete. Preprints, published versions and the December splicing revisions have separate scopes. Full edition equivalence and priority for the combination are open.

**Decision.** Keep the common-positive charge. Stop the direct transfer on the specified packed family. For a different family first test whether the true intersection contains an easily verified enlargement of all common positives, after conditioning on everything the machine already knows. A useful successor would rule out such a fast enlargement for a fresh source before trying to accumulate motion. The constant range $`1\le\delta\le2`$ is unresolved. Neither a threshold-uniform time gain nor a complexity-class conclusion follows.
