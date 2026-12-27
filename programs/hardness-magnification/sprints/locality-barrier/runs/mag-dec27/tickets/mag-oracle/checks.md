# Evidence and decision

**Candidate, locality.** [Equation (5)](comparison.md#match-the-lower-test-to-the-packed-construction) matches the exact quadratic decision to one language answering single-bit queries. [Equations (1)–(3)](degree.md) show both the first failing gate price and the valid charge. [Equation (4)](transfer.md) characterizes the whole family obtained by varying the scalar score under the same free decoding rule. The starting revision was `e6cdacf44cc920e48bc3516375ea41f61ba6613d`. The first proof reached main in `d8232699e13d240fbe0a6924ae617823051f9259`.

**Decision.** Retire this charge as a route to a superlinear bound. On any $N$ input bits the best normalized score of this form gains at most $`N-1`$ for $`N\ge1`$. At a thin cut the sparse decision has already forced nearly all of that gain. A proposed successor should distinguish the cost of computing a test from the number of signals sufficient to determine it. One test is to demand a bound for a circuit in which the root reads a different joint encoding and no explicit validity bit is exposed below the root. The ordinary charge must still hold after that redesign. Equation (3) survives this change but remains capped. No conclusion about the optimal ordinary size, priority or a class separation follows.

## Checks

Run from the repository root.

```sh
dir=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle
python3 -B "$dir/check.py"
(cd lean && ~/.elan/bin/lean "../$dir/Substitution.lean")
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```

* [Finite controls](check.py) compare the maximum increase over all 16 Boolean tests against the joint product price on all 65,808 two-output maps of one to three inputs. A further 6,400 substitutions on a five-signal state include correlated pins, repeated pins, carried old outputs and all pairs of two-bit operations. There are 50 separate comparisons of minimum observation counts on that state.
* For all 255 nonempty supports on three bits the check tests the degree lower bound. For all 119 qualifying function and block pairs it tests the conclusion of the symmetry argument directly by signed counts after fixing outside bits.
* Twenty-four arithmetic checks cover both encodings and both tree shapes at $`n\in\{64,65,93,128,193,512\}`$. They sum the layers independently of the edge formulas, including a short final join when needed. No truth table of those lengths is built. The script does not compute MCSP.
* [Lean coverage and axioms](transfer.md#local-substitution-and-formal-scope) concern determination by lists of signals, the arity rule and composition. The real degree argument and the oracle construction remain hand proofs. The tests do not constitute independent review.

## Comparisons and attribution

The [startup report](../../reports/2026-12-27-032444-startup.md) at `37d1884212d4cba5dd329b51a8b8c2c46dfd31d2` bounds how many bits a disjoint block must convey. Here the score measures products of those bits and also applies to a cut carrying mixed signals. Neither result justifies summing across overlapping work. The [SYNTH comparison](../mag-synth/endpoint.md) at `9641bf467cd3f80874340ab28035acefa0aa901c` records stronger **ordinary** linear bounds, including the reported $`72N/35`$ eventual comparison from [Thistlethwaite v3](https://zenodo.org/records/25138478). Treat that as an external preprint comparison, with no reliance on it in the proofs. This test makes no coefficient claim. I checked the newer CSLib Frontier pin used by SYNTH as well as the indexed one. The [state width](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Magnification.lean#L182-L184), [certificate length](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/Circuit/Boolean/Encoding/Certificate.lean#L151) and [required quantifiers](https://github.com/cslib-community/cslib-frontier/blob/838830de9de5f4905f98a734b134628a9445ce6a/CslibFrontier/Computability/MCSP/Magnification.lean#L733) agree for these calculations. The header here is our own fixed-threshold framing. Neither external Lean checkout was rebuilt.

The [published comparisons](comparison.md#which-published-parameters-apply) credit the merge and locality constructions. The December 27 search used the programs and historical indices, full-text and declaration matches for oracle gates, substitution and multilinear or product degree, and the academic query for hardness magnification. I checked citation records for arXiv 1911.08297, DOI 10.1145/3538391 and DOI 10.1145/3313276.3316396, plus primary statements. The local S2AG snapshot of November 10 had restricted fields and dates, and the arXiv metadata window extended through December 25. Local semantic search fell back to lexical search with stale vectors. The citation tool returned no reference rows for those identifiers. The [program search](../../../../../../../2026-12-27-search.md) supplies additional reference leads. The searches are incomplete. No novelty inference is drawn from missing matches.
