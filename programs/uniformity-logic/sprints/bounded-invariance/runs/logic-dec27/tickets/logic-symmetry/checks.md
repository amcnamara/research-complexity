# Evidence for the symmetry comparison

[Result and clock](result.md) · [Sentence and witness](guard.md) · [Orbit bound](orbits.md) · [Obligation](../../../../../../OBLIGATIONS.md)

## What is being claimed

This is a structural test of a proposed transfer. The deduction combines a fixed-slot first-order sentence, a bound in terms of the still interchangeable names, and a symmetric simulation at the per-description clock. The lower bound is about one restricted implementation. The fragment itself has an ordinary polynomial-time test. No conclusion about existence of the general inspector, proof translation, or a separation of complexity classes follows. Priority and independent review are open.

### Adverse cases

| Test | Consequence |
|---|---|
| One name, only the binary slot asking for unequal bits on that name twice | There is no map. Treating repeated positions as independent would give a spurious disagreement. |
| One name, both opposite unary slots marked | Each slot separately admits a color. No common coloring works. |
| No marked slots | Every Boolean map works. The first failure is $d$, and no name can be distinguished equivariantly when $`m\ge2`$. |
| $`n\lt d`$ or the structure is any digraph other than a directed path of size $d$ | The order comparison cannot create a witness. |
| Correctly linked positions supplied as an additional input | The permutation action changes. Equation (3) provides symmetric access to the ordered bits. An unrelated ordered set of positions alone does not. |
| Every name interchangeable and $`n=d=m\ge2`$ | Even this growing first-failure scale on positive tables has the circuit obstruction and an ordinary polynomial-time comparison. Different values of $m$ use different descriptions. |

## Replay and coverage

From the repository root, with Lean on the search path, run

```sh
t=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry
python3 -B "$t/blocks.py"
(cd lean && lean "../$`t/Guard.lean" && lean "../`$t/Projection.lean" && lean "../$t/Reply.lean")
node graph/github_math.cjs "$t"/{guard,orbits,result,checks}.md
node --test graph/test_markdown_math.cjs
```

[Guard.lean](Guard.lean), [Projection.lean](Projection.lean) and [Reply.lean](Reply.lean) use only `Std` from Lean 4.19.0. The declarations print the following axioms.

| Declaration | Checked scope | Axioms |
|---|---|---|
| `BoundedGuard.clauses_iff` | One common assignment from endpoint patterns, both directions | `propext`, `Classical.choice`, `Quot.sound` |
| `BoundedGuard.first_failure` | Semantic guarded disagreement iff bound reached and assignment exists | `propext`, `Classical.choice`, `Quot.sound` |
| `NameProjection.image_hom` | A map on a relational image preserves the marks iff its composite does | none |
| `NameProjection.common_coloring` | Shared coloring and two fixed pin values, both directions | `Quot.sound` |
| `NameProjection.reindex` | Transport of the entire image table by a change of names | `propext`, `Quot.sound` |
| `BlockReply.announce` | Candidate block responses yield one bijection before the name is selected | `Classical.choice` |

In `common_coloring` the map on the two new symbols is required to have the stated values. The two unary marks implement this condition. [The finite check](blocks.py) exercises the order of moves on one fixed base only. The text encoding, group argument, global game invariant, graph existence estimate, circuit constructions and clocks are hand arguments.

## Attribution and versions

* [Atserias, Bulatov and Dawar, ICALP 2007](https://doi.org/10.1007/978-3-540-73420-8_49), [author copy, pp. 4–7](https://www.cl.cam.ac.uk/~ad260/papers/abd-icalp07.pdf#page=4), and [TCS 410 (2009)](https://doi.org/10.1016/j.tcs.2008.12.049) are published work. The numbering used here is from the conference author copy. Definition 1 includes arities one and two as well as three. Equations (1)–(3), Lemmas 2–3 and Theorem 4 supply the cubic construction and its qualitative obstruction. We spell out how the offer can precede the selected name.
* [Anderson and Dawar, Theory of Computing Systems 60 (2017), pp. 521–551](https://doi.org/10.1007/s00224-016-9692-2) is the published version. Theorem 5 concerns the logical characterizations including uniform polynomial size. The relevant orbit condition is in Definition 10 and [Theorem 6, pp. 547–548](https://link.springer.com/content/pdf/10.1007%2Fs00224-016-9692-2.pdf#page=28). [January 2014 preprint](https://arxiv.org/abs/1401.1125v1) has different numbering.
* [Dixon and Mortimer, Permutation Groups (1996), Theorem 5.2B](https://doi.org/10.1007/978-1-4612-0731-3) is the group dependency. We use the strict-index statement as restated by [Dawar and Wilsenach, v3, 30 August 2024, Theorem 4.10](https://arxiv.org/pdf/2107.10986v3#page=14). The related [ITCS 2022 paper](https://doi.org/10.4230/LIPIcs.ITCS.2022.52) uses different numbers. Their [Theory of Computing 21 (2025), Theorem 6.4](https://theoryofcomputing.org/articles/v021a014/v021a014.pdf#page=17) treats graph classes. The multiset proof here handles the actual tuple signature and fixed names.
* The quantitative comparison has close precedents. [Castro-Silva, Gur and Strelchuk, ITCS 2026, Theorem 5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol362-itcs2026/html/LIPIcs.ITCS.2026.35/LIPIcs.ITCS.2026.35.html) state an exponential classical symmetric threshold size bound under independent clause and variable permutations. Their [matrix input](https://arxiv.org/pdf/2501.01214#page=35) uses two sorts. Here there is one action on variable names in fixed arity slots, the resource is the largest gate orbit, and the inspector reads a sentence. We make no claim to the first exponential symmetry obstruction.
* The [earlier source audit](https://github.com/amcnamara/research-complexity/blob/39c242123c50c251609b5b8f0ff60d29e1c783d0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-invariants/sources.md) located the group and game statements. That ticket tests mean ranks in a different model. The [public Lean declaration](https://github.com/cslib-community/cslib-frontier/blob/5e232e88820c060d511553d42682003091bc816a/CslibFrontier/Computability/Circuit/Boolean/SymmetricCircuit/CountingInvariance.lean#L1037) `eval_eq_of_size_lt_choose` is a related total-size comparison. Its indexed statement was inspected only. No external proof library was built or imported.

**Search limits.** On 27 December 2026 UTC, searched the program records, local text and semantic collections, formal declarations and the scholarly index for symmetric circuits, counting invariance, fixed-point logic, partially named inputs and affine systems. The scholar snapshot reported S2AG CS v2 through 10 November 2026 with citing years from 2020, arXiv 316 with updates through 25 December and Crossref links from July. Searches by DOI and preprint for Anderson–Dawar returned the same paper. The ICALP identifier resolved for the affine paper where the journal identifier missed in S2AG. Reference coverage was incomplete. The local historical graph reported staleness. The preprint PDF for Anderson–Dawar was indexed and retrieved. OpenAlex throttled both requested DOI refreshes. The primary texts above were checked directly. No search result establishes priority.
