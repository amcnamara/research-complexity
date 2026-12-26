# Handback on shifted graphic nullity

**Restricted obstruction for EVEN.** At the start $`a=\lfloor n^2/8\rfloor`$ on bipartite graphs of side $n$, take any diverging legal width $W$ and put $`w=\min(\lfloor(W-1)/2\rfloor,\lfloor\log_2 n\rfloor)`$. The [first-drop argument](shift.md) and [padding calculation](range.md) require $`n^{\Omega(w)}`$ sites for one positive DAG in the following interface.

* An edge filter can depend positively on the graphic nullities of **all** fixed restrictions of the graph, even jointly with its total edge count. Raw bits gate the individual retained edges.
* A site checks odd incidence on the resulting subgraph by local support and parity masks. Each branch guesses at most $`O(\log n)`$ parities. Any number of schedules, shared gates, repeated intersections of returned domains and adaptive choice of the next mask are allowed as specified in the proof.
* Combine the acceptance bits and rank signals by arbitrary positive logic. There is no requirement that the individual filters preserve paths, forests, components or true witnesses. A polynomial number of extra filter choices per site on the upper inputs also fails. The estimate has a pointwise bounded-error version and a tradeoff for larger branch lengths.

The conclusion concerns this circuit interface. Whether one polynomial exponent handles a growing width for unrestricted positive circuits at every start remains open here, both for EVEN and for perfect matching. On the experiment itself the [feedback construction](range.md#a-positive-way-past-the-example) uses zero guessed parities and $`O(n^5)`$ binary gates. Its final filter uses $`O(w\log n)`$ bits beyond the rank data, of the required order for polynomially many sites. Every step is deterministic. The construction only promises correctness on the paired inputs.

## Which previous methods are affected?

The [initial range](https://github.com/amcnamara/research-complexity/blob/a9042377fa3345a31092e041a0a60c1460a49680/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-bottom/bottom.md) uses one raw graph and one list of schedules. Under a logarithmic cap a list can isolate all classes of unresolved edges. With the new starting rank, a site that retains too many complete cycles at both hubs has nonempty local supports even on the false input. To avoid that problem it must anticipate many missing positions. The number of such positions that the first dropping site can cover gives the lower bound.

At a fixed nullity the [forest guard](https://github.com/amcnamara/research-complexity/blob/380d9dd23831da0885f05810c0ef2e15ead7b0f2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-nullity/nullity.md#extending-by-one-rank) tests EVEN using both signs of the greedy skips. In the adjacent-level recursion, the next negative skip approximation uses previous **decision** bits on edge deletions. The same recursion works for EVEN by using just the all-odd guard in place of the matching test. An odd component cannot become all even after deletion, and the rank-decreasing supports for the skip bits are the same cycles. That method pays for all deletion locations at each step. Its feedback is allowed to move many mask bits, so the static-filter lower bound does not apply to it unchanged. The [prior independent check](https://github.com/amcnamara/research-complexity/blob/b02f321779a0196ec52843838c3d3458c597bf72/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-nullity/review.md) covers adjacent matching and the scalar query. It supplies no verdict on this obstruction.

**Next decision.** A candidate compression using earlier decisions should specify what those decisions reveal about attachments outside the cycles. Count the distinct resulting core masks before applying the lower bound. A proof that only the rank data matter needs to account for the positive missing-leaf test on the paired experiment. A test using all raw connectivity information or using a different decoder needs its own argument.

## Checks and reproducibility

From the repository root use Lean 4.19.0 and Python 3.

```sh
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-shift
(cd lean && lean "../$d/Petals.lean")
python3 -B "$d/paired.py"
```

[Petals.lean](Petals.lean) verifies the implication for a list of parity masks along the chosen branch. `prune` deletes a petal hit in one position until no such mask remains, leaving at least one petal on each side. `localSupport` constructs local parity witnesses for each permitted bit. `survives` gives nonempty supported subdomains containing the branch word under the vertex incidence hypotheses. Each reports `propext`, `Classical.choice` and `Quot.sound`. The graph construction, transfer to schedules and circuits, probability and count, padding, and feedback bounds remain hand proofs.

[paired.py](paired.py) uses the positive binary gate routines of [controls.py at the earlier pin](https://github.com/amcnamara/research-complexity/blob/a9042377fa3345a31092e041a0a60c1460a49680/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-bottom/controls.py). A packed bit lane represents one member of one pair. The output counts below are the numbers of lower inputs accepted by the fixed filter for $`k=0,1,2`$ respectively. Every upper input was rejected by those filters. The final column counts all binary gates of the separate feedback control on the union of the tested positions, including the first tests and the positive address encoder. That circuit agreed on every pair.

| Side | Petals per copy | Cycle length | Opened per copy | Pairs | Fixed counts | Feedback gates |
|---:|---:|---:|---:|---:|---|---:|
| 11 | 2 | 4 | 1 | 4 | 2, 3, 4 | 613,521 |
| 19 | 2 | 4 | 1 | 4 | 2, 3, 4 | 1,578,933 |
| 17 | 2 | 6 | 2 | 16 | 1, 4, 16 | 2,121,625 |
| 15 | 3 | 4 | 2 | 12 | 3, 5, 8 | 2,088,963 |
| 29 | 3 | 6 | 1 | 12 | 3, 6, 9 | 10,161,429 |

The side-19 case adds nullity five by private-leaf padding. On the unfiltered upper graphs with three petals per copy, a separate two-step adaptive test retained both values of every core edge after union over the branches. Exact rational arithmetic verified 12,320 comparisons of the refined fraction with the simpler bound. At side 48 the independent component calculation alone verified four pairs at ranks 288 and 290. These tests do not enumerate arbitrary circuits.

## Prior comparison

The relevant local obstruction is a **stopping set**. See [Richardson and Urbanke, preliminary version of October 18, 2007, Definition 3.138 and Lemma 3.140](https://www.karlin.mff.cuni.cz/~holub/soubory/ModernCodingTheory.pdf#page=150) and the [Di et al. journal record](https://doi.org/10.1109/TIT.2002.1003839). The present application needs local support even with two parity defects. It also needs survival under adaptive masks and a count across many filtered graphs. [Bessière et al., Theorem 2](https://arxiv.org/pdf/0905.3757#page=4) connects propagation to monotone circuits. [Backdoor Decomposable Monotone Circuits, Definition 3](https://ojs.aaai.org/index.php/AAAI/article/download/16501/16308#page=4) imposes disjoint variable sets at conjunctions. Here filters can share every raw variable and the outside restriction is on their information. The [BAND count](https://github.com/amcnamara/research-complexity/blob/cb018b75a715ecf151c5bc970b7460d431c792f7/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-advice/product.md) also considers a first drop. Its signed calls to guarded descriptions and its family of different targets do not supply this one-predicate graph pair.

Shared-index searches covered graphic nullity, positive forest parity, isolated hits, parity checks and stopping sets. The local academic snapshot lists S2AG CS v2 dated 2026-11-10, Crossref to arXiv through 2026-07 and arXiv metadata through 2026-12-25. I sampled references and citations using the Di DOI, the propagation preprint and both [preprint](https://arxiv.org/abs/1811.09435) and [published](https://doi.org/10.1609/aaai.v35i5.16501) identifiers for the decomposability comparison. A broad title query hit a temporary space limit. Direct DOI lookup succeeded. Indexed outgoing references for Di et al. and the propagation preprint were absent, and I used the book for the stopping-set statement. Coverage and edition comparison remain incomplete. Priority is open.
