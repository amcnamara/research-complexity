# Free weights and the number of common pairs

**Handback for [promise](../../../../../../OBLIGATIONS.md). Candidate proof.** Removing every free-input weight constraint eliminates the earlier obstruction for a unique actual pair. At three pairs a **count** obstruction survives in the query model, even if all signed totals outside the required triples are redesigned. A single shared oracle makes this obstruction coexist with $`\mathsf{NP}\subseteq\mathsf{SPP}`$.

## Decision by regime

The original words are all ordered pairs of nonzero genuine endpoints of the same Boolean label, with the product of their incoming-minus-outgoing signs. Retain a distinguished copy of every word with its sign. Every tag carries an actual word and that word's label. A singleton intersection forces total signed weight one at the promised cardinalities. On disjoint instances there are no words. On doubly mixed instances the signed weights are arbitrary. Count all passing tags **per pair**, before cancellation, on all inputs unless a row specifies otherwise.

| Regime | Finding |
|---|---|
| One common pair on either singleton side | [One copy for a positive, three for a negative](printed.md), tight and unconditional. Apply the rule independently to all words off promise. |
| Exactly three, one or three, or one through three | In the [query family](three.md), for $N$ addresses and $q$ additional reads per tag, $`p q^2\ge (N-1)(N-2)/1920`$ when $`1\le q\le (N-1)/8`$. Here $p$ is the **average passing count on a specified doubly mixed slice** above a uniform marked pair. A block construction matches the order for $`q\ge2`$. |
| One through three, bound only on promised inputs | At most six passing tags there suffice by plain inclusion-exclusion over earlier pairs. Large mixed lists are then allowed. |
| Fixed exact $`m\ge2`$ versus all counts through $m$ | [Sharp exponent](multiplicity.md) of $N/q$ in the query model is $L-1$ for exact multiplicity, where $L$ is the largest prime power dividing $m$. For a cap it is $m-1$. For example the two exponents for six are two and five. |
| Unbounded multiplicity | With [only the root answer on the right](multiplicity.md), the threshold is $N-1$ extra reads even allowing any finite number of tags. With ordinary printed circuits, even a bound only on singleton inputs yields the [full per-assignment criterion](printed.md) and implies $`\mathsf{NP}\subseteq\mathsf{SPP}`$. |

In the three-pair test the known pair has the same vertices, signs, labels and local mutual edges when alone, in a triple or in a large mixed instance. Among any five addresses, integer totals inferred from just singleton and pair data cannot equal one on all ten triples. Expand the residual above an individual pair. Each nonzero contribution needs a passing path reading both remaining addresses. A path with few reads persists on enough **mixed** rows that summing the passing counts there forces the bound. No guess about how the verifier chooses the free weights enters that sum.

**Uniform access.** [The printed criterion](printed.md) removes the graphs. Two fixed polynomially bounded witness counts evaluated at a circuit and one satisfying assignment must have differences summing to one over the assignments at each required cardinality. The earlier [bounded counts for NP indicators](https://github.com/amcnamara/research-complexity/blob/8b7d656993c896c8d80432f3e6fb098ab4c6d5d4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-bounded-tags/counts.md) suffice. Their earlier necessity argument fixed mixed or disjoint weights and is unavailable here.

[The oracle comparison](oracle.md) allows full printed access with explicit oracle gates. A uniform polynomial time verifier correct even just on triples incurs more than $`(2^n-1)(2^n-2)/(2000 q(n)^2)`$ passing tags above an actual pair on mixed inputs infinitely often, for raw arity $n$ and polynomial read bound $q(n)$. The descriptions have $`O(n\log(n+1))`$ bits for $`n\ge2`$. The same oracle supplies exact GapP indicators for NP. The proof bounds the loss from truncating hidden pivot reads **without assuming a cap on triple inputs**. It rules out a relativizing proof from SPP containment with those gates. No impossibility is shown for ordinary printed circuits. No graph routing, reduction of full endpoint search, general separator lower bound or ordinary class separation is claimed.

**Next decision.** For printed circuits, does the per-assignment condition for exactly three imply its simultaneous version for one and three, by a transformation preserving polynomial accepted counts on dense circuits? The query exponents agree. A rule for exactly three might assign arbitrary values to the unique satisfying assignment. The block upper bound uses direct access to enough of the row to test earlier occurrences and does not settle that printed implication.

## Exposure and changes of approach

I wrote the [preceding result](https://github.com/amcnamara/research-complexity/blob/8b7d656993c896c8d80432f3e6fb098ab4c6d5d4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-bounded-tags/evidence.md), the matching comparisons and the prior free-case normalization. Before looking up comparisons I recorded exposure to those proofs, bounded ambiguity and gap-class results, and predicted the unique sign rule and a linear query tradeoff by packing changed accepting paths. I then recorded a stronger test using five addresses, second differences over one word and mixed-row survival, before testing it. A fourth-mark certificate makes the high-cost inputs genuinely mixed. The proposed higher-order extension predicted the differing exponents at exact six and capped six before the finite tests. The oracle prediction used longer hidden indices and truncation before testing the loss estimate. This is a continuation by the same author with no independent verification credit.

## Comparative evidence and priority

* [Srinivasan and Venkitesh, *On Vanishing Properties of Polynomials on Symmetric Sets of the Boolean Cube, in Positive Characteristic*, 9 November 2021, Theorem 1.5](https://arxiv.org/pdf/2111.05445#page=3) gives the single-layer closure used for comparison. It already implies the modular degree obstruction at dimension $m+L-1$ for a prime dividing $L$. [The proof here](multiplicity.md) establishes the needed special case by a coefficient calculation. The claimed additional conclusion prices how often accepting paths are present on a different, mixed layer.
* [Liu, *A Paturi Theorem for Signed Subcube Representations*, 6 August 2026, Theorems 2.1 and 2.2](https://arxiv.org/pdf/2608.06256#page=5) studies approximate weight and sparsity for symmetric functions. Our requirement is exact and integral on a specified layer, with a cost on **passing** copies for a given genuine witness on other inputs. No symmetric choice of the completion is assumed.
* [Fenner, Fortnow and Kurtz, *Gap-Definable Counting Classes*, Definitions 5.1 and 5.2 and Theorem 5.9](https://www.cse.sc.edu/~fenner/papers/gaps.pdf) distinguish an indicator gap and a bounded numerical gap. The size bound here is on the counts before subtraction. [Beigel, *On the Relativized Power of Additional Accepting Paths*, author abstract](https://www.cis.temple.edu/~beigel/papers/ukp-structures.html) gives related separations by ambiguity. We allow a separate bounded list above every actual pair, including when the number of pairs is exponential, and require SPP containment in the comparison oracle.

I checked terminology and alternate formulations through the program and cumulative index with lexical and semantic search, the offline scholar graph, and current public searches. Leads included signed subcubes, single-layer degree, ambiguity bounds, witness isolation, counting classes and oracle separations. The cumulative graph warned of staleness. Offline snapshots reported S2AG CS v2 dated 2026-11-10 with partial citing years, arXiv 316 through 2026-12-25, and Crossref to arXiv dated 2026-07. I checked available reference and citation records in both directions under the two arXiv identifiers and the 1989 and 1991 conference identifiers. The single-layer record was arXiv-only there. No separate journal node was resolved for either arXiv lead, and the queried [gap journal identifier](https://doi.org/10.1016/S0022-0000%2805%2980024-8) had no local match. Several older reference lists were empty. Editions and older attribution are incomplete. **Priority remains open** for the passing-count and joint oracle results. The degree test for OR, modular degree argument and binomial identities are not claimed as discoveries.

## Checks and limits

Replay from the checkout root with the pinned toolchain and built Mathlib dependencies.

```sh
set -e
D=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unique-free-tags
PACKAGES="$HOME/Workspace/math/.lake/packages"
for file in Five Weight Instance
do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PACKAGES"/*/.lake/build/lib/lean)" \
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$D/$file.lean")
done
python3 -B "$D/check.py"
node graph/github_math.cjs "$D"/*.md
```

Lean 4.19.0 and Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`. All printed axioms lie in `propext`, `Classical.choice` and `Quot.sound`. [Instance.lean](Instance.lean) checks both labelled graphs for arbitrary activation predicates, including source validity, exact baseline pair parametrization and sign. [Five.lean](Five.lean) checks the five-address contradiction, decomposition into anchor differences, nonzero leaf test and block-count identity. [Weight.lean](Weight.lean) checks leaf charge arithmetic and the quantitative oracle loss deductions. The path interpretation, sampling and double counting, higher layers, uniform reductions and oracle construction are written proofs.

[check.py](check.py) reconstructs the maps on 1,112 cases through three address bits and compares the local data at a fixed pair as marks change. It includes the disjoint, one-pair, three-pair and mixed cases. It checks the arithmetic for multiplicities two through 512, 12,288 block-rule cases, 2,520 exact hypergeometric estimates and 232 conditional pivot distributions for a scaled example with two dependent blocks. These are finite checks, with no simulated class separation.
