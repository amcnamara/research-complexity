# Attribution and verification for the Glasser draft

Local working record, December 21, 2026 Pacific. [Manuscript](../Glasser.pdf) · [LaTeX](Glasser.tex) · [Screening index](Search.tsv)

## Assessment

I found no earlier theorem in the sources checked that implies the three starred entries under the original nonuniform complex conventions. This is a provisional priority assessment. It is strongest for the precise question in Table 3. The lead theorem has an elementary proof independent of the appendix. The appendix, the stationary criterion and the quantitative upper bound should each be assessed separately for priority. There is no claim of being first to separate classical and quantum-inspired models broadly.

The three entries are consequences of **one** lower bound. They should be counted once. A reader interested solely in the conjectures needs Sections 1–3. Section 4 supplies a different source for chronological order. Section 5 bounds the maximum cost of approximation. Appendix A verifies the matrix route already proposed by the original authors.

The byline follows the existing [CubicMatching source](../CubicMatching/CubicMatching.tex) provisionally. No author approval or external peer review is implied. The draft describes the AI contribution. The mathematical records already exist in earlier Git history. This document and the manuscript make no claim that a future preprint would be the first public disclosure. Nothing in this draft package was submitted or circulated.

## Attribution by result

| Draft | Earlier work to credit | What the draft adds, subject to review |
|---|---|---|
| Theorem 1.1 and Corollary 1.2 | [Glasser et al., NeurIPS 2019, Prop. 1, Prop. 3 and Table 3](https://arxiv.org/pdf/1907.03741v2#page=7) give the implications and conjectures. Prop. 5 already gives growing real Born rank at nonnegative width two. Section 4 raises approximation. | One binary source with all three bounded ranks equal to two, arbitrary complex phases, site- and length-dependent cores, vanishing overlap at fixed width, even under reordering. No lower bound of exponential width is claimed. |
| Lemmas 2.1–3.1 | [Oseledets](https://doi.org/10.1137/090752286) for ranks of tensor unfoldings. Conditioning, Gram factorization and the affinity inequality are elementary. [Adhikary et al., supplement](https://proceedings.mlr.press/v130/adhikary21a/adhikary21a-supp.pdf#page=2) use reachability and a convexity obstruction in a uniform model. | The interval selection for potentially singular, changing maps, the inverse acting on reachable spans, and the decaying-survival block are the main proof steps to compare. No minimal-state identification is assumed. Squared terminal norms are essential when the future is summed out. |
| Theorem 1.3 and Proposition 4.1 | [Adhikary et al., Thm 4.2 and Cor. 4.1](https://proceedings.mlr.press/v130/adhikary21a/adhikary21a.pdf#page=7) prove a related uniform, nonterminating separation. [Zonnios, Boyd and Binder](https://arxiv.org/pdf/2412.12812) study spectra of transfer operators. [Sundar and Elliott](https://arxiv.org/pdf/2601.16126v2#page=1) explicitly add and then forget output labels. | A ratio of two letter maps acts on a table of terminal tests. A negative dominant eigenvalue forces a contradiction even at finite horizon. The strictly positive rational example is stationary and mixing. Only chronological order is proved here. Two states refer to joint transition-emission matrices. |
| Theorem 1.4 | [Verstraete and Cirac, Lemma 1](https://arxiv.org/pdf/cond-mat/0505140v1#page=1) and [Oseledets](https://doi.org/10.1137/090752286) give the standard passage from cut errors to one train. [De las Cuevas, Klingler and Netzer, Cor. 30 and Remark 31](https://arxiv.org/pdf/2004.10219v2#page=25) concern different hypotheses and norms. [Budzinskiy](https://arxiv.org/abs/2407.03250) treats entrywise approximation for function-generated matrices under regularity assumptions. | Dyadic cells give a relative square-root approximation with a dimension-independent Frobenius error even at zero entries. The draft claims an existence bound. It makes no algorithmic novelty claim. |
| Theorem A.1 | [Glasser et al., p. 7, Lemmas 9 and 16](https://arxiv.org/pdf/1907.03741v2#page=21) already give the sufficient condition, a strict finite example and a binary lifting principle. Their [acknowledgments](https://arxiv.org/pdf/1907.03741v2#page=11) credit João Gouveia for suggesting the proof of Lemma 9. [Goucha and Gouveia](https://doi.org/10.1137/19M1289820) define phaseless rank. [Poonen and Slavov, Thm 1.5](https://arxiv.org/pdf/2001.08672v3#page=2) supply the Bertini theorem. | The explicit positive Hankel family at nonnegative rank three and the argument forcing unbounded phaseless rank of its entrywise root. The exact family approaches uniform. It is deliberately separate from the robust theorem. |

### Additional checks on scope

* [Loconte, Mengel and Vergari](https://arxiv.org/pdf/2408.11778v3#page=3) and [Wang and Van den Broeck](https://arxiv.org/pdf/2408.00876v2#page=3) treat relevant lower bounds against a single real square. An arbitrary complex amplitude permits two real squares. [Mapping the Succinctness of Non-Monotone Probabilistic Circuits](https://arxiv.org/pdf/2612.18359#page=1) compares different circuit classes. Any translation would need the correct direction, a bounded-width chain on the source side and arbitrary phases on the target side.
* [De las Cuevas and Netzer](https://arxiv.org/pdf/1907.03664v2#page=6) minimize over Hermitian operator roots. [Earlier purification separations](https://arxiv.org/abs/1308.1914) and [translation-invariant purification obstructions](https://arxiv.org/abs/1512.05709) have different source and target resources. [Fanizza, Lumbreras and Winter](https://arxiv.org/abs/2209.11225) study finite-dimensional realization in other model classes. The classical generators used in the draft can already be realized by unrestricted quantum instruments via [Monràs, Beige and Wiesner, Eqs. 19–20](https://arxiv.org/pdf/1002.2337#page=11).
* [Yang et al.](https://arxiv.org/abs/2404.10338) study dimension reduction in sampling. [Elliott](https://arxiv.org/abs/2105.06285) treats quantum implementations of nondeterministic models. Memory entropy, an enlarged alphabet, a rate of fidelity loss and fixed whole-word variation distance require distinct comparisons.
* [MPO approximation complexity](https://arxiv.org/abs/2605.11471) asks about producing KL approximators. [Low-rank matrix signing](https://arxiv.org/abs/2607.04875) treats a different constraint on roots. Full phaseless rank, complex PSD minimality and ordinary sign choices do not alone yield the divergence in Appendix A. See the [earlier technical comparison](../../metrics/information-dec20b/j20-timing-glasser.md).

## Search coverage and limitations

The [earlier screen](../../metrics/2026-12-21-glasser-priority.md) used OpenAlex and Semantic Scholar. This pass expanded the citation graph around approximation, purifications, stochastic processes, phaseless rank, geometry and probabilistic modeling. Direct searches also used web and arXiv literature search, checked the original article and supplement, and followed selected references in both directions. Crossref was used to verify bibliographic information. Some earlier Semantic Scholar requests were rate limited.

| Coverage | Count |
|---|---:|
| Earlier normalized title groups | 388 |
| Second pass groups including overlap | 286 |
| Additional groups after title matching | 216 |
| Combined title groups | 604 |
| Groups citing Glasser in the original two-index screen | 206 |
| Groups with an abstract in either pass | 527 |
| Distinct arXiv records with extracted text across both passes | 435 |
| Groups with only a title in the automated data | 48 |

These counts describe automated screening with selected manual comparisons. They do not mean 604 independent papers were read in full. Title normalization removes non-ASCII-alphanumeric characters and folds case. Versions can split or merge. Abstracts and PDF extraction can miss equations or alternative terminology. Different searches sometimes returned the same work. Direct web checks outside the index are not included in the counts. No database establishes that a proof has never appeared.

The tab-separated index gives search A (earlier), B (expanded), or AB. Direct means that a citing record was returned for a Glasser seed. The arXiv and text columns identify records located and those with extracted text. A dash denotes an empty field. The flags use the earlier screen's groups of terms for ranks, conjectures, model scope, tests such as separation, and complex amplitudes. A bibliography alone can trigger a flag. The expanded screen also searched the extracted texts for the authors of the earlier results, nonuniform HMMs, norm-observable models, unbounded ranks and Born separation language. This includes relevant results found without an exact title or citation match.

Additional search families included arbitrary phase and magnitude constraints, entrywise square roots, rank-one PSD factorizations, hidden Markov and weighted automata, rational series and Hadamard products, q-samples and enlarged alphabets, bond growth for purification, real versus complex squared circuits, read-once branching programs, fixed-error approximation, order freedom, and potential corrections or withdrawals. No new match was found in these searches. A prior theorem allowing separate arbitrary complex cores at every site and length, or one implying the matrix obstruction under fixed nonnegative rank, would change this assessment.

### Expanded OpenAlex citation seeds

Each row uses the cited paper's OpenAlex ID in a works query filtered by citations. Counts overlap. One seed had no indexed citations at query time.

| Paper | Seed | Rows |
|---|---|---:|
| [2004.10219](https://arxiv.org/abs/2004.10219) | [W3018602723](https://openalex.org/W3018602723) | 12 |
| [1909.02417](https://arxiv.org/abs/1909.02417) | [W2972297085](https://openalex.org/W2972297085) | 10 |
| [1907.03664](https://arxiv.org/abs/1907.03664) | [W2954726043](https://openalex.org/W2954726043) | 18 |
| [1308.1914](https://arxiv.org/abs/1308.1914) | [W1992787289](https://openalex.org/W1992787289) | 119 |
| [2209.11225](https://arxiv.org/abs/2209.11225) | [W4391973042](https://openalex.org/W4391973042) | 31 |
| [1912.02098](https://arxiv.org/abs/1912.02098) | [W2994538455](https://openalex.org/W2994538455) | 23 |
| [2407.03250](https://arxiv.org/abs/2407.03250) | [W4400376897](https://openalex.org/W4400376897) | 10 |
| [2512.17090](https://arxiv.org/abs/2512.17090) | [W7116911106](https://openalex.org/W7116911106) | 11 |
| [2605.11471](https://arxiv.org/abs/2605.11471) | [W7161028852](https://openalex.org/W7161028852) | 0 |
| [2607.04875](https://arxiv.org/abs/2607.04875) | [W7167638071](https://openalex.org/W7167638071) | 3 |
| [2001.08672](https://arxiv.org/abs/2001.08672) | [W3047069174](https://openalex.org/W3047069174) | 14 |
| [2106.12974](https://arxiv.org/abs/2106.12974) | [W3173538149](https://openalex.org/W3173538149) | 67 |

## Verification and remaining review

The [internal geometric check](../../metrics/information-dec20b/j20-check-bertini.md), [block and ordering check](../../metrics/information-dec20b/j20-check-born-tv.md), [stationary check](../../metrics/information-dec20b/j20-check-ratio.md) and [upper bound](../../metrics/information-dec20b/j20-rank-born-upper.md) predate this draft. They are project work, not external peer review. The appendix uses density of every infinite subsequence and the upper bound uses the binomial tail directly.

Replayed locally for this draft against repository revision `ec3e5c735b2a3507d1492bb5439ccd2f860403d2`. All eight Python scripts exited successfully. Five Lean files passed on Lean 4.19.0 at trust zero with warnings treated as errors. The printed dependencies use at most the standard axioms. The [verification log](Checks.txt) records the outputs. The finite tests include 40,320 permutations of a small system and 16,875 stationary controls. The scripts validate working arguments, not the typeset text. They do not quantify over all complex phases. The compactness and conditional affinity steps, general spectral obstruction, square-root construction, and algebraic geometry still need mathematical review.

Reproduce from the repository root with Python 3.13 and NumPy, the project's Lean installation and the existing Mathlib checkout.

```sh
(
  set -e
  cd metrics/information-dec20b
  for name in rank-born-tv check-born-tv ratio check-ratio bertini check-bertini rank-born-upper check-compile
  do
    python3.13 -B "j20-$name.py"
  done
)
(
  set -e
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for name in rank-born-tv check-born-tv check-ratio check-bertini rank-born-upper
  do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../metrics/information-dec20b/j20-$name.lean"
  done
)
```

To rebuild the standalone manuscript with the embedded bibliography, run `tectonic --outdir preprints preprints/Glasser/Glasser.tex` from the repository root. This draft used Tectonic 0.17.0.

The highest-value external checks are the passage from the two invertible maps to an inverse on the same reachable span, conditioning on a common history after integrating the full future, and conjugation on the irreducible inverse image in Appendix A. A specialist should also compare the upper bound to approximation results outside the tensor-network terminology. Confirm the byline and the scope of the AI assistance statement before any circulation.
