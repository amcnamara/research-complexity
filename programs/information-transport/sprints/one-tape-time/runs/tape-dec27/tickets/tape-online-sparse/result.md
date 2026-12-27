# Sparse replies preserve the delayed parity exponent under sound guessing

ONLINE · [Online obligation](../../../../../../OBLIGATIONS.md) · Candidate hand proof · Independent review and priority open

**Yes.** For each fixed machine and oracle as below, for some constants $`a,b\gt0`$ and all sufficiently large $n$,

```math
\Pr\!\left[\exists\text{ accepting path with }
  \max(D,L)\le a\,n^{2-\nu}/\ell^{3/2}\right]
\le 2^{-b n/\sqrt\ell},
\qquad \ell=\log_2(n+2).
```

Draw $n$ independent fair data and request pairs in order. The required final bit is the XOR of $`x_t z_i`$ over all $`i-t=2^j`$, $`j\ge0`$. In the [local model](replay.md#model) the input may pause. There is one blank work tape, one head, no clock and one unreadable append-only word. Each submission gives a stateless Boolean reply and erases the word. Every positive must have some accepting path. Every accepting path on every input must be sound. Allow unrestricted private binary choices, ambiguity and adaptive submissions.

At each positive length $m$, either YES or NO has at most $`2^{C m^\nu\log_2(m+2)}`$ words, with $C$ fixed and $`0\lt\nu\lt1`$ fixed. The rare side may change with length. Count all unit work moves through the decision in $D$ and all submitted bits in $L$, with repeats, on the **same** path. A final abandoned word is unrestricted. The conclusion holds also conditional on positive inputs with an adjusted constant.

## Joint conclusion

Off the indicated exceptional set every accepting path satisfies the [stronger tradeoff](joint.md#the-path-statement)

```math
A+A^{1-\nu}L^\nu=\Omega(n/\ell^{3/2}),
\qquad A=1+D/n .
```

If every branch halts, $D$ alone meets the lower bound for the maximum. A sufficiently long stationary stretch would repeat a local configuration before any erasure or at two empty-buffer restarts, allowing an infinite branch. [Without this totality assumption](joint.md#two-meanings-of-halting) the joint bound persists, but an example has zero moves and $`\Theta((n/\ell)^{1/\nu})`$ submitted bits on its unique accepting path per positive. This matches the small-motion bound.

## What pays for a reply?

1. [Fix the visits and the split](replay.md#choosing-one-split-on-a-path). Use one cheap work boundary or a prefix strip snapshot and two cheap boundaries. The resulting input split has enough binary mixed rank for every positive rectangle to have small mass. A continuation flag distinguishes carrying one word through several junctions from erasing and rebuilding an identical prefix. Count each spanning **submission** once.
2. [Choose rectangles on the submitted words](replay.md#sparse-and-common-replies). With $K$ rare words, singletons suffice on the rare side. On the other side, take one product per occupied row and pool all unoccupied rows. Each answer costs at most $`\log_2(K+1)`$ bits on every split. A fractional cover reduces the common cost to $`\frac12\log_2 K+O(1)`$ for nonempty catalogues.
3. [Keep both donors intact](replay.md#sound-pasting). Each owner replays all its visits and choices from one retained path. All shared words give the prescribed replies simultaneously. Local calls, even empty calls and runs of different durations, see their own true words. A pasted acceptance need only exist. Its own cost or membership in the original record is irrelevant.
4. [Sum the charges](joint.md#from-names-to-the-joint-bound). For $h$ spanning submissions with lengths $`m_i`$, concavity gives $`\sum_i m_i^\nu\le h^{1-\nu}L^\nu`$. Here $`h=O(A)`$. Counts of all calls or private choices never enter. This proves the requested result without using the sharper fractional estimate.

## What a path near the bound must do

The result covers [actual small-circuit membership as an oracle](joint.md#genuine-circuit-tests) at truth-table lengths $`m=2^j`$ and size $`\lfloor m^\nu\rfloor`$ by counting circuit descriptions. At costs within polylogarithmic factors of the balanced exponent, [the additional conclusion](joint.md#what-must-a-fast-path-actually-use) forces many calls of length within polylogarithmic factors of $n$. Both fragments of each selected word admit rare completions, though only a tiny fraction of the catalogue agrees with either fragment. Even allowing one catalogue entry to cover different calls on different sides and splits, at least $`n^{1-\nu}/(\log n)^{O(1)}`$ **distinct** rare words are needed to supply one fragment per selected call. They need never be the machine's submitted words. The proof charges each [shared representative](joint.md#sharing-an-entry-across-submissions) once.

| Control | Outcome |
| --- | --- |
| [Ordinary half equality](controls.md#ordinary-equality-is-outside-the-count-hypothesis) | Both answer sets violate the sparsity assumption. A cheap factorization coexists with an expensive YES cover and near-linear unambiguous acceptance. |
| [Padded inequality](controls.md#can-the-common-answer-do-all-the-work) | All accepting replies are common. Malformed inputs have short violations, but correctly formatted common entries contain an identity matrix. The square-root fractional estimate is sharp up to constants. |
| [Padded equality](controls.md#a-family-attaining-the-two-exponents-together) | Every common reply has a short violation. Paths confined to those replies need nearly quadratic movement for polynomial submitted lengths, while rare replies support the tradeoff. |
| [Deterministic price example](../tape-online-price/sweeps.md#quantifiers-and-cost) | For rational $`0\lt\nu\lt1`$, a count-limited surrogate already achieves $`n^{2-\nu}\,\mathrm{polylog}(n)`$ time on every input. The exponent cannot improve from cardinality alone. |

The examples give no matching upper bound for genuine circuit tests. Nor does the lower bound decide the [raw-table objective](../../../../../../STATE.md). That objective lacks the independent pair law and mixed-rank premise used here.

## Provenance and verification

* The supervisor proposed testing occupied rows for the common answer and charging each spanning submission once. The [deterministic length argument](../tape-online-replies/scale.md#proof-by-charging-submitted-lengths-once) at `c5d406f07184d9442e08a01a52454af20279c827` used uniqueness of local histories. The [one-equality proof](../tape-online-guess/lower.md#soundness-of-all-compatible-mixtures) at `f50a5b3efe207bb8e304dc8f2460ec6939804338` allowed ambiguity with one check. The [SCALE projections](../tape-scale-queries/queries.md#what-crosses-a-visit-boundary) and [negative certificates](../tape-scale-queries/polarity.md#another-price-for-unrestricted-negative-calls) at `69e938735126c4e58ee2eac0151020e14805ebc2` are earlier ways to preserve genuine replies. The sharing argument here permits common answers without monotonicity. The [price comparison](../tape-online-price/result.md) is pinned at `3fc7cee8ebf2699d30c5900f57aa85710a4cfa03`.
* [Clifford, Jalsenius and Sach, 2019, section 4.2](https://theoryofcomputing.org/articles/v015a002/v015a002.pdf#page=15) use the dyadic lag pattern with online outputs. [Maass, 1985, pp. 677–679 and Theorem 3.3](https://igi-web.tugraz.at/PDF/25.pdf#page=3) treats nondeterministic one-work-tape time with one-way input on another language. [Pighizzini, 2009, p. 5](https://arxiv.org/pdf/0905.1271v1#page=5) illustrates crossing-sequence pasting in the off-line model. [Cheraghchi, Hirahara, Myrisiotis and Yoshida, STACS 2021, Theorem 16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=11) treat randomized MCSP with arbitrary oracle and subpolynomial query lengths. The present argument concerns any sound acceptance on a different target, allowing long erased submissions.
* [On multi-partition communication complexity, section 2](https://doi.org/10.1016/j.ic.2004.05.002) allows different partitions in a rectangle cover. [Karchmer, Kushilevitz and Nisan, 1995, Definition 2.3](https://web.vu.lt/mif/s.jukna/Knizka/KKN95.pdf#page=3) give the fractional cover convention. The [rank induction and counting details](replay.md#rectangles-on-the-input) identify the geometric precedent. The tape argument must supply simultaneous compatibility across all adaptive words on one path-dependent cut.
* Searches covered sparse oracles, crossing sequences, nondeterministic covers, bicliques, erasing buffers and multi-partition communication. Program vectors were available and older history vectors stale. The offline graph used S2AG CS v2 dated 10 November 2026, citing years from 2020, July 2026 Crossref links and arXiv updates through 25 December. Reference and citation checks included the Maass conference version, Pighizzini, the multi-partition paper, the streaming preprint, the graph rank preprint, the fractional-cover conference and journal identifiers, and the STACS and journal identifiers for MCSP. Some journal identifiers had no matches and several records lacked outbound references. A broad academic search exceeded temporary storage, so title, identifier and primary-text checks supplied the comparison. Priority remains open.

[Capture.lean](Capture.lean) checks row preservation and the finite averaging step with the [command and axiom list](replay.md#verification-scope). From this folder run `python3 -B mix.py` and `python3 -B controls.py` for the [transcript audit](replay.md#verification-scope) and [layout and sharing checks](controls.md#finite-checks). The geometry, joint path induction, asymptotics and physical constructions remain hand proofs.

**Next decision.** Independently check the narrow continuation with a still-live word, the orientation of shared completion pointers and the all-branch halting premise. For the genuine oracle the remaining question is whether its actual joint answers can support the required simultaneous projections on a physical path. Counting alone cannot rule that out.
