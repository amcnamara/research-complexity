# Full negation cost with every labelled degree supplied

**GLOBAL · candidate for [global](../../../../../../OBLIGATIONS.md). Yes.** One exact HALF-CLIQUE circuit can force a deterministic reader to spend **all** its NOTs on a single class of graphs with identical labelled degrees. This remains true with every vertex permutation available and, asymptotically, with the multiset of neighbour degrees at each labelled vertex supplied too. A different degree class works at every middle weight for the same circuit.

## Quantifiers and price

Use [native HC and the common basis](../../../../../../../negation-bounds.md). There are $`N=\binom v2`$ labelled edge bits, $`k=\lceil v/2\rceil`$, and $F$ tests for a clique of size at least $k$. Start with any exact nonuniform DAG of $B$ binary AND or OR gates and $q$ unary NOTs, including input negations. There are no restrictions on depth, wiring or sharing. Put $`K=2^q`$. In the main case construct one exact circuit with $p=q+1$ NOTs and $`B+O(N^2)`$ binary gates. The old binary gates occur once. Each NOT is essential under replacement of its output by either constant. The integer $T$ is formed from its actual NOT inputs in the specified topological order, most significant first.

The reader receives every comparison $`[2T(\pi x)+F(x)\ge d]`$, for all permutations $`\pi`$ and integer cuts $d$, plus arbitrary functions of the stipulated degree information. All other logic uses the same charged basis. For each integer $`\lceil N/3\rceil\le t\le\lfloor2N/3\rfloor`$ the following bounds hold even if a separate reader of unlimited binary size is designed for that class.

| Information and construction | Size range | Wrong graphs forced with at most $q$ reader NOTs |
|---|---|---|
| [Every labelled degree](fibre.md) | $`v\ge256`$, $`K\le\lfloor v/64\rfloor^2`$ | At least $`2^{\lfloor N/64\rfloor}`$ |
| [Every labelled neighbourhood degree list](lists.md) | $`K=o(N)`$, all large orders | At least $`Y_t\,2^{-o(N)}`$, where $`Y_t`$ is the **whole layer** yes count |

The second error exponent matches the trivial constant no upper bound to $o(N)$ in the logarithm. No fixed fraction is asserted. Both ranges include $`K=O(N/\log N)`$ eventually. Exact readout with $p$ NOTs uses the identity column alone.

## What changed

The [previous alternating rank](https://github.com/amcnamara/research-complexity/blob/7a8bca6f263f14e0f60292f762b636d20254eb9e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-orbits/chain.md) was computed from degrees throughout its low region. Supplying degrees would have revealed that rank. Here the switches in [the first proof](fibre.md#one-labelled-degree-vector-for-every-score-at-weight-t) independently change the clique answer and an internal edge count while keeping each degree fixed. A single circuit produces scores $`0,1,\ldots,2K+1`$ there, the same in **every** permutation column. The comparison inputs form an increasing chain with $K$ required drops of the answer. Any $q$-NOT reader has at most $K-1$ drops. A missed drop loses an entire score class.

For the stronger result, a positive common-neighbour test retains every clique while removing the edges carrying most of the choice of a dense graph. [Matching opposite degrees](lists.md#matching-the-degrees-at-both-ends-of-each-switch) makes the switches preserve even each vertex's neighbourhood degree list. [Counting at fixed weight](lists.md#one-filler-count-at-every-central-weight) and bounding the number of distinct list tuples retain the leading logarithm of the whole layer's yes count within one tuple per weight.

In particular match rank-zero yes graphs to rank-one no graphs within the fixed degrees. These disjoint reversed pairs persist for every order statistic of relabelled ranks. **No middle weight** meets the [small reversal packing hypothesis](https://github.com/amcnamara/research-complexity/blob/eda394fd4efce3579e68a6d8605f5a42f3726c7c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/reversals.md) for these circuits. Already the finite multiplicity exceeds its allowance $`2^{\lfloor N/128\rfloor}`$.

## Boundaries for the decision

* **Capacity.** More generally use $`p\gt q`$ and $`L=2^p-2^q`$ within the stated switch ranges. An $r$-NOT reader loses at least $`\max(0,L+1-2^r)`$ times the per-row bound. [Every rank can be occupied](boundary.md#occupying-every-rank-including-a-test-at-zero-extra-nots) at a higher binary price, with a sufficient condition for zero extra source NOTs. No unconditional zero-extra assertion follows.
* **Information.** The first obstruction disappears with one bit counting whether the eligible edge threshold is met. The second survives all raw edge counts by degree class. It disappears if [degrees after the filter](lists.md#which-additional-information-breaks-this-construction) are supplied. Raw graph access gives the starting $q$-NOT circuit directly.
* **Error.** A bound on the number of errors of one deterministic reader is stronger here than high pointwise success by a distribution over readers. With an external choice of circuit, [equation (8)](boundary.md#exact-pointwise-error-in-a-different-model) is sharp on the exhibited rows. For any transcript with $`p\ge2`$, $p-1$ NOTs always suffice for two-thirds pointwise success in that model.

**Decision.** Discard a transfer that must work on every feasible exact witness using degree advice and positive comparisons of its scores, even if almost its whole NOT budget can be spent again. A route through the existence of a better witness, or through information about the raw graph beyond the supplied statistics, remains open. This gives no increase in the lower budget for native HC or K3. It asserts neither existence of a small starting circuit nor hardness against arbitrary redesign.

## Evidence and attribution

* [Direct proof and checks](fibre.md#checks-and-dependencies) at `cddb0005d3a0978e779a66a7443648c57e75ee0d`. [Dense extension and controls](lists.md#finite-controls) at `c570eb3cfcff503f9f1968dd55b89c7ad836991b`. [Capacity and pointwise tolerance](boundary.md) at `d95f7c1a3a2d38ba6a474a5c71ba99037e4893e6`. Lean 4.19.0 checks the conditional prefix and error inequalities and the output mask. Graph construction, concentration, gate implementation and costs are hand proofs. Four small dense controls missed a sufficient filter test, as recorded with the larger successes.
* [Markov](https://doi.org/10.1145/320941.320945) supplies the decrease bound. [Morizumi, Theorems 1 and 2](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1799-13.pdf#page=2) states that theorem and proves the corresponding probabilistic lower bound. [Fathi v1, Lemma 7 and Proposition 11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) and [the prior comparison](https://github.com/amcnamara/research-complexity/blob/71b866ef57964fd83517c1373d40da46d361d282/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md) precede this use of transcript tests. The Fathi reference uses the [indexed copy](../../../../../../../../metrics/2026-12-25-circuits/documents.tsv). The graph statistics, degree-preserving switches and triangle support have prior sources linked in the proofs. The proposed contribution is their simultaneous realization with one exact transcript, fixed labelled side information and the stated error guarantees.
* Starting revision `57849d821dc2395d50416cb7e35a384d8c18e378`. Searches on 26 December 2026 included shared program and historical records, semantic matches, graph degree switches, joint degree matrices, rich clubs, neighbourhood degree lists, triangle support and inversion complexity. The academic graph included the S2AG CS snapshot of 10 November 2026 with citing years from 2020, Crossref links to arXiv through July 2026 and arXiv metadata through 25 December. Citation and reference checks included both identifiers for Barrus, Barrus–Donovan, Colizza et al. and Stanton–Pinar, and the Markov DOI. The Fathi DOI had no citation match there. Reference lists were sparse, some vector coverage was incomplete and the original Markov publisher page was unavailable in the web check. Primary graph texts and Morizumi's proof were inspected. Independent review and priority remain open.

From the repository root run

```sh
d=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-degrees
for f in fibre splice lists boundary
do
  python3 -B "$d/$f.py" || exit 1
done
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Fibre.lean")
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```
