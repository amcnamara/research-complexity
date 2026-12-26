# Which central-band simulations can share signed calls?

**BAND decision for the middle obligation.** The common signed-call recipe fails for every growing width, even $`D=\lfloor\log_2\log_2\log_2 N\rfloor`$. A template means one fixed monotone wiring for a given length and size budget, into which copies of the supplied two-sign circuit are plugged. A different template for every description has much greater power. The universal existence of a polynomial-size monotone circuit for **each** target remains open. These are candidate results for review.

| Evidence | Statement | Boundary |
|---|---|---|
| [First differing call](barrier.md) | At least $`\frac12(N/(2d))^{\lceil d/2\rceil}`$ calls for exact simulation of $D=d+1$ central layers, $`1\le d\le N/4`$. Pointwise error $`\epsilon\lt1/2`$ adds factor $`1-2\epsilon`$. | Arbitrary reuse, depth, adaptive monotone wiring and both output signs. Supplied circuits may behave adversarially on inconsistent signed literals. |
| [Advice lower bound](advice.md) | With polynomially many calls, specifying target-dependent wiring for the hidden-set family needs $`(1-o(1))Kd\log_2 n`$ bits. Free monotone computation attains this leading term. | $K$ polynomially many addressed sets on $n$ data bits, $`N=n+2\lceil\log_2 K\rceil`$, $`d\to\infty`$, $`\log d=o(\log n)`$. |
| [Decoder](buckets.md) | Polynomial gate size with $`O(Kd\log n)`$ bits of choice up to logarithmic width. More generally one signed call per class covering relative minimal positives. | Even a threshold can require superpolynomially many classes under direct covering. |
| [Coded inputs](permissions.md) | One two-sign copy of an arbitrary inner test suffices on $`1+c\log_2 n`$ active permission layers, rounded down, for fixed $c$ and all large lengths in Fathi's setting. | Uses exposed interpolation coordinates. The cover by unambiguous information sets itself needs at least $64^t$ sets for $t$ extra permissions. |

## Implications for simulation

The [padding argument](../../../../../../../../metrics/2026-12-25-circuits/central-bands.md) predicts an additive saving of $`\log_2 D-O(1)`$ NOTs if one fixed size exponent works for all relevant targets and lengths. The prediction was recorded before synthesis. The hypothesis has not been obtained. In particular, no sparse matching assumption is needed for these results, and no general NOT saving or circuit separation follows.

Two consequences clarify how much preprocessing the obstruction allows.

* A bounded sequence of adaptive, input-independent evaluations of the target can be included in the call count. At each exact probe both signs are supplied. Thus any Boolean function of the preceding answers can be implemented by a monotone map on those pairs. Even a choice among different subsequent wirings based only on the answers can be simulated with one call site per subsequent time step. Compute branch indicators by conjunctions of signed answers, multiplex each pair of query rails and the final output, and pad shorter branches. The intervening monotone maps are free in the lower bound. Consequently polynomially many offline evaluations do not repair the recipe. For deterministic preprocessing reading $h$ additional bits of the description adaptively, fix the string of read answers as advice. This leaves at most $2^h$ such templates, so the advice bound applies.
* The advice lower bound also holds if each menu entry is a distribution of polynomial-call templates with a pointwise inverse-polynomial advantage over guessing. Choose one successful entry for each target. For each entry take an odd polynomial number of independent samples followed by monotone majority. Hoeffding's inequality gives error at most $`\exp(-2R\gamma^2)`$ for $R$ samples and advantage $`\gamma`$. There are at most $`2^{nK+N}`$ target-input pairs for the fixed guarded descriptions. Choose $R$ so their total error bound is below one. Fixing the samples yields a deterministic menu of the same cardinality with polynomially many calls. This argument uses one choice per target valid on every input.

Reopen the general question for a transformation that exploits internal gates or a structural cover of the difficult positives after cheap monotone gates handle the rest. A separate check should attack the conditioning in the many-address argument, especially a template querying one address to decide another. For the coded extension test whether decoding survives when every listed information set is ambiguous. The clean-set count alone gives no lower bound for that task.

## Verification

Run from the repository root with the pinned toolchain.

```sh
ticket=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band
python3 -B "$ticket/check.py"
(cd lean && ~/.elan/bin/lean "../$ticket/SignedCalls.lean")
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

[Lean 4.19.0](SignedCalls.lean) checks the two guarded signs, exact agreement at a first reversal and the deterministic union bound on a finite list of incidences. The order-preservation premises for the traces and the two per-site incidence caps are explicit hypotheses. Both `firstDrop` and `incidenceBound` report only `propext`, `Classical.choice` and `Quot.sound`. The conversion of a circuit DAG to traces, binomial estimates, randomization, advice argument and upper constructions are hand arguments.

[Finite checks](check.py) exhaust 157,464 ordered comparisons on four coordinates and verify the endpoint caps through nine coordinates. The three cube partitions give 17,850 hidden-set tests, including a class with two distinct members and a clash count dropping from four to one to zero. The small evaluation code over five letters passes all 25,625 active inputs with nonempty positions, of which 3,425 contain a word. This last check tests interpolation and intersections with all pairs as information sets. It does not check the asymptotic affine covering or section. No circuit synthesis or large search was used.

## Source and priority record

* [Kardeş, arXiv v1, posted 30 November 2026, `5](https://arxiv.org/abs/2612.00464v1) and [Fathi, deposited v1, 23 December 2026, Lemma 29, Theorems 84 and 136, p. 240](https://zenodo.org/records/25582128) are the primary preprint comparisons. Both PDFs match the [25 December hashes](../../../../../../../../metrics/2026-12-25-circuits/documents.tsv). The later-version check returned v1 for both. Fixed-width simulation, a prescribed threshold query and a two-weight permitted-word predicate have different quantifiers. The affine section is Fathi's. The growing interval for that predicate uses a new argument here. No independent audit of the manuscripts is claimed.
* [SparseWindow](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.lean) shares masked restrictions and color states near the tails. Inspected as source. The latest path commit checked, `10c36c36c518a508ee73563021141fda9bb57640`, had identical bytes. No external Lean build.
* The free-gate advice construction is the classical constant-weight code method of [Graham and Sloane, 1980, p. 38](https://fanchunggraham.ucsd.edu/ron/papers/80_05_constant_weight.pdf#page=2) followed by monotone enumeration. The polynomial decoder uses the familiar [unique-neighbor argument](https://cseweb.ucsd.edu/classes/sp21/cse291-g/CSE_291_Expanders_and_HDX_Course_Notes.pdf#page=22) for removing ambiguities. The additional tasks here are recovering count parities from monotone capacity tests and enforcing consistency without detecting missing options. [Krajíček and Oliveira, v3](https://arxiv.org/abs/1704.06241v3) charge locality of auxiliary oracle inputs. The interface here charges signed evaluations of one supplied target in a common computation.
* Searched the program, historical and academic indexes by middle layers, pseudo-complements, monotone oracle circuits, constant-weight codes and erasure decoding, plus public searches for related simulation and hazard-free bounds. The local S2AG CS snapshot is dated 10 November 2026, arXiv metadata runs through 23 December and Crossref links are partial. Citation queries for Kardeş by arXiv and DOI and for the Fathi record and concept DOIs yielded no usable local citation graph. The [OpenAlex ledger](../../../../../../../../metrics/2026-12-25-circuits/citations.tsv) includes five incoming Kardeş records, including Fathi. These checks do not establish priority.
