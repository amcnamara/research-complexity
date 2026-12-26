# SHARE handback on joint internal success

**Decision for reuse.** Two increasing bits sharing all NOTs can lose the scalar conversion. At every fixed $`q\ge1`$, joint success $`2/3`$ on the source side can require **one extra shared NOT** inside a single circuit at size $`(n+1)^{O(1)}(s+1)`$. That extra NOT always suffices. At $`q=1`$ two NOTs even give deterministic exact answers. A zero-NOT source can keep zero. All claims concern joint correctness on each input separately. We make no requirement to reproduce the distribution of the answers.

The negative answer uses the established exponential monotone separation of Tardos. The optional near-square and linear bit lower bounds use an additional sparse matching premise. The circuit proofs are hand arguments, with partial Lean coverage and finite gate replays. **Candidate. Independent review and priority remain open.**

| Evidence | Consequence |
|---|---|
| [Two-color construction and extraction (1)–(6)](obstruction.md), `0343f413fdfaf6b15f92df8834a6c68264c9438f` | Three equally likely circuits suffice externally. With the same NOT cap inside, even unlimited finite positive coin inputs and a fixed loss of success at fixed budget cannot recover the claimed gate bound. |
| [Common rank selection (7)–(9)](upper.md), `16521d051286e26490c5123b5b425603effa5837` | One additional NOT and $`O(\log(n+2))`$ fair inputs suffice. The same construction handles arbitrarily many answers with polynomial dependence on their number, starting even with marginal success on a shared DAG. |
| [Two fair models (10)–(11)](prices.md), `8bac3610b16595576520c6a23d80bc35c4705af6` | The lower bound survives a bounded fair external sampler. It gives a power of supplied size strictly above one. For fixed positive $q$, allowing unrestricted polynomial overhead in both size and length is equivalent to the open deterministic last-NOT elimination problem. |
| [External branches and free coin complements (12)–(20)](branches.md), `9aca932d07d911ef0e50e64ac5fd89ab5a717de2` | On this one-NOT family a fixed external law with unlimited extra positive coins works efficiently exactly when a subset has mass one third. Under the sparse premise some examples require order $n$ free coin complements even with unlimited positive coins. |

## Why two outputs change the decision

The [scalar conversion](../neg-share-internal/conversion.md) at `b2d5b517c3c70d0bb46d53d64a10ac257ab7b97b` preserves the success threshold for increasing targets. Sorting a short dyadic list can also preserve the one-bit marginal at a fixed input. The [supervisor's chain result](../../reports/2026-12-26-065058-chains.md) at `7d27e718b517d1b19cd5dd16966bcf5bf28ec9ed` uses positive ordered score prefixes to address a scalar output. Here both functions are increasing. Neither has any actual chain fall.

In the three-row example at guard count one, the correct pair is $01$. The tuples of rank and answers are

```math
(0,01),\quad(0,10),\quad(1,01).
```

Sorting the two scores $`2r+a`$ and $`2r+c`$ separately and reading a common position now gives $`00,11,01`$. Both marginal successes remain $`2/3`$. Joint success falls from $`2/3`$ to $`1/3`$. This local example refutes the sorting rule alone. It uses the three hypothetical positions with equal weights to test the coupling, without assuming a fair tape can sample thirds.

To rule out redesign of the receiver, (1)–(5) use two downsets of the **same** coin cube at a single datum. In the displayed rows they would be disjoint sets of mass one third each. The gate lower bound forces approximate versions of those constraints by replacing hard blocks under product laws. Harris's inequality prevents the requisite disjointness. A true increasing chain of data alternating between $10$ and $01$ would be impossible. The replacement laws only limit the expected drop of small positive tests.

This differs also from the [selector question](../neg-share-coins/proof.md) at `8a3f769a31d621bcd1869125fb84b309f1337f4e`, where correctness of individual entries was given and whole-vector correctness was sought externally. The present counterexample already has joint success. The [SYNTH comparison](../neg-synth-internal/models.md) at `25c0332f6812c06c9d256e6de3a0662fcf0b19dc` distinguishes joint replay across distinct data from marginal simulation. The obstruction here needs only two answers at the **same input**. The source is randomized. It does not yield this size separation from an exact source at the same cap, which could simply ignore all coin wires.

## Prior work and dependencies

* [Morizumi, RIMS 1799 (2012), sections 2–3 and Theorem 2](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1799-13.pdf#page=2) uses independent fair inputs and counts chain decreases for scalar success. [Markov's systems result](https://doi.org/10.1145/320941.320945) concerns deterministic inversion complexity. Neither chain count on the actual increasing pair supplies (5). [Harris (1960)](https://doi.org/10.1017/S0305004100034241) supplies the positive association principle. The product case is proved here. The local [earlier mean argument](../../../../../../../../lean/NoHitAfterACommonTranslate.lean#L30) at `0c878855700324f81fda9cb3599d76ae507fbadf` is a formal precedent for conditioning on one bit.
* [Fathi, A Computational Analogue of Arrow's Theorem, v1, December 23, 2026](https://zenodo.org/records/25582128), [PDF](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf), SHA-256 `45d5ef2ff93d7d3ee5ed7b8c8db35dd3ceea352d321aad378d9ee7d0eec6236c`. I used the local text of the [indexed edition](../../../../../../../../metrics/2026-12-25-circuits/documents.tsv) when the web record was unavailable. Lemma 7 supplies frozen comparisons, Theorem 17 the directed change argument, Theorem 30 the weight split, and Theorem 47 a scalar external table. Here a different coordinate falls at each consecutive replacement. The additional inequality uses order in the random wires at rank zero.
* [Sheshadri, v2, section 1.2 and Theorem 17, (35), p. 30](https://arxiv.org/pdf/2608.07611v2#page=30) uses an external law and a single positive comparison with a common baseline for the OR of independent ballots. Our comparison pays for all $`b+1`$ odd cuts of the losing coordinate, allowing the untouched later blocks to contain yes points. See [the earlier minimax extraction for selectors](../neg-share-coins/monotone.md) at `8a3f769a31d621bcd1869125fb84b309f1337f4e`. The lower bound here uses joint success and correlation in addition to the directed comparison.
* [Tardos (1987), pp. 141–142](https://www.cs.cornell.edu/~eva/Gap.Between.Monotone.NonMonotone.Circuit.Complexity.is.Exponential.pdf) gives an increasing polynomial-time family with exponential monotone gap in a power of the bit length. Only the weak positive exponent is required. The [input to the sharper estimate](prices.md#a-power-of-the-supplied-size) uses [Cslib Frontier's degree-three lower bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L107) and [HOST's build record](../neg-host/build.md) at `bf6b132256758aaf731d17ec3d3ff73bc102461d`. I did not rebuild that library. The [supervisor's (3)](../../reports/2026-12-26-070558-linear-tape.md) at `394af06e7b32732bdc504957785569f8553e7453` yields the linear rate in (20). The new resource there is the count of free coin **complements**.

I searched the program and historical indexes by text and meaning, formal declarations by name, and the offline academic graph and web for inversion complexity, shared answers, probabilistic circuits and association of monotone events. The November 10, 2026 S2AG CS snapshot has citing years from 2020 and abstracts from 2018. The Crossref to arXiv data run through July 2026 and arXiv metadata through December 25. Some semantic shards were stale. The two Morizumi records led to [Jukna](https://arxiv.org/abs/2012.12798), with no complete historical references. The S2AG entry matched to `2608.07611` had a different title from the arXiv record and primary PDF, so its citation links were excluded. Fathi's DOI lacked an adequate local citation graph. These are coverage limits on priority.


## Reproduction and limits

Run from the root with Lean 4.19.0, Std and Python with assertions on.

```sh
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-joint
set -e
for file in Joint Round Moments; do
  ~/.elan/bin/lean +leanprover/lean4:v4.19.0 -t0 -DwarningAsError=true "$d/$file.lean"
done
python3 -B "$d/replay.py"
python3 -B "$d/profiles.py"
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

[Joint.lean](Joint.lean) proves the fair-cube correlation inequality, the counting identities for the mixed target $01$ and a linear inequality on its answers. For $N$ equally likely words let $X,W,C$ count respectively the first downset in (2), rank zero with first bit one, and second bit one. Let $a$ cover the shortage in three times the number of jointly correct words relative to $`2N`$. Then

```math
X+6W+2N\le6C+4a.
```

The last lemma takes common-scale counts after averaging, now with $`a=3\sigma N`$ and $`d=3\delta N`$, and assumes the directed comparisons for the first cut, second transition and subsequent steps. It gives $`N\le6t(2a+(b+1)d)`$, corresponding to the slightly stronger constant $`1/18`$ in (5). The hand proof with $`1/21`$ applies to real weights directly.

[Round.lean](Round.lean) verifies (8)'s range, the number of jumps on a complete fair tape and recovery of an arbitrary answer from (9) at the shared jump. It assumes the odd-cut specification. [Moments.lean](Moments.lean) checks the four-event identities, multiplication estimates and rounding error used in (13)–(18). Its last lemma uses integer moments with a common denominator. The hypotheses include association at fixed data, directed one- and two-copy comparisons and the convexity estimate for rounding branches. The variance variable is the squared deviation averaged around one third. Positive circuit realizations, minimax, sampling, gate growth, and extension of the moment calculation to arbitrary real laws are hand arguments.

The axiom reports give no axioms for `Moments.partition`. They give `propext` and `Quot.sound` for `Joint.harris`, `Joint.obstruction`, `Round.votes`, `Round.budget` and `Moments.nearest`. The remaining printed declarations `Joint.Trial.counts`, `Joint.mixed`, `Round.recover`, `Moments.multiply` and `Moments.separation` additionally use `Classical.choice`.

[replay.py](replay.py) builds charged binary gates and counts every NOT. It checks the failed sorting rule, 28,673 ordered pairs of downsets through four coins and 8,051 small two-slice profiles. It verifies the table, increasingness, all point corrections (10) and both decoders on the three-block example. The small block uses $`h=x_0\lor(x_1\land x_2)`$ on four bits, with guard weight at least two, $`P=x_0\lor g`$ and $`C=g\land h`$. This deliberately easy function tests the encoding. It gives no hardness evidence. Further examples use the truncated binary index as input and the alternating colors directly, with no increasingness promise. Every activation at the designated jump recovers both answers. The output lists constructed gate counts without minimization.

| Source NOTs | Data bits | List length | Largest source | Receiver gates | Receiver NOTs | Minimum joint successes |
|---|---|---|---|---|---|---|
| 1 | 12 | 3 | 101 | 760 | 2 | 1 of 1 |
| 1 | 12 | 3 | 101 | 844 | 2 | 11 of 16 |
| 1 | 2 | 3 | 17 | 340 | 2 | 11 of 16 |
| 2 | 4 | 3 | 58 | 1,715 | 3 | 22 of 32 |
| 3 | 5 | 3 | 148 | 7,704 | 4 | 86 of 128 |
| 4 | 6 | 3 | 354 | 33,511 | 5 | 171 of 256 |
| 2 | 4 | 15 | 58 | 13,679 | 3 | 22 of 32 |

[profiles.py](profiles.py) enumerates a separate ordered model with target $`10,01,10,01`$. A state consists of one rank bit and a pair, ordered first by rank then by coordinatewise inclusion at equal rank. Of 4,096 four-state sequences, 259 are ordered. Weight the correctness indicators by $`1,2,2,1`$, counting each adjacent edge's two endpoints. Both endpoints can be correct only at a rank change, so the weighted sum is at most four. Success $`2/3`$ everywhere forces equality on each positive-mass sequence. The six tight sequences group by switch edge in counts one, four and one. Every middle-switch sequence is incomparable to the two others. The early and late sequences are comparable. The script also checks the two-branch implementation at masses $`1/3,2/3`$. This is a finite control for the mechanism behind (12). It does not replace the approximate comparisons on the actual data.

**Next decision.** Independently test the first odd cut and the averaging order in (2)–(5), then the change from same-branch products to fresh-branch products in (16)–(18). After that, test whether the criterion on an external choice remains sufficient and necessary at higher fixed NOT budgets for the alternating pairs. At one NOT the upper and lower events are both available on the middle two replacements. At a larger cap the first replacement controls only rank zero, and the next can use additional ranks. The unrestricted deterministic scalar question stays separate.
