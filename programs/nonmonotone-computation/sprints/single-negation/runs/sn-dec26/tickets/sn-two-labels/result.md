# Two new right labels suffice for positive redesign

**Yes, as a candidate bound for [reuse](../../../../../../OBLIGATIONS.md).** In the full [single-output one-miss model](../../../../SPRINT.md#opening-independent-review), suppose every accepted pair at the missed query has $`|s(q)\setminus s(p)|\le2`$ in distinct raw labels. With $B$ binary gates counting the guard, $w$ consistent prime width and $`n\le B+1`$ used raw labels, the total increasing output satisfies

```math
S_0(f)\le B+1+B(w^2+w^3)+w\left(\min(n,w)\left(1+n+\binom{n}{2}\right)+2\right)
       = O\big((B+w+1)^4\big).
```

The redesign computes a single shared positive answer. It works for arbitrary exterior contexts, repeated gate uses, depth and fan-out. There is no promise on the output inputs, on rejected pairs or on how frequently a raw label occurs. Choosing the wiring is nonuniform. After any disjoint input identifications the resulting circuit remains positive by wiring, with at most one all-one rectangle per default matrix under the zero guard.

## Why the local test is enough

1. [Complete a support, (3)–(4)](proof.md#a-fixed-family-on-many-inputs). In any fixed family, if every member misses at most two labels on the current word, containment is a linear test of its constant, singleton and pair incidences over the two-element field. A basis of actual members preserves existence of a completed member. Test only those conjunctions positively. The circuit pays for no negations, parity or rank computation.
2. [Activate the correct family, (5)–(8)](proof.md#applying-the-family-test-to-an-actual-prime). Take for each left prime all right proofs that pair with **every** proof in that prime. An enabled proof in the prime enforces the local promise for its entire family. The actual left slice of any accepted pair supplies a covering prime. The opposite slice lets long conjunctions use existing right-prime bits even if different proofs turn them on.
3. [Compose once](proof.md#the-whole-circuit). The repaired bit plugs into the mixed proof tables at its own gate. Adding the low cofactor gives the total output. This is a direct sufficient condition after the [lift-price result](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-lift-price/result.md). No universal stability premise about redesigned guards is used.

The same argument works for each fixed bound on added labels, or for boundedly many distinct positive deficits at a covering family on each minimal true word. The [extension](proof.md#extensions-and-the-first-missing-implication) also permits multiple missed primes individually satisfying the support bound. These forms are deductions from the argument, pending independent review.

## Comparisons and limits

* The [one-label weighted threshold](examples.md#one-missing-label-then-two) is valid. Already two disjoint pairs defeat a single weighted threshold on raw bits. The basis handles arbitrary families of unrestricted cardinality. If the deficit bound grows, counting rules out one polynomial for arbitrary families given only their input length.
* [Realizable families](examples.md#two-different-extremes-in-the-same-construction) can be exponential even at width four. Alternatively, every left prime can require quadratically many retained supports in (7)–(8). This counts entries of those formulas, allowing sharing of repeated terms. It gives no circuit lower bound.
* The [previous selected-column condition](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/repair.md#a-local-test-with-an-ordinary-circuit) measures rejecting unions against individual patterns. The [two gaps](examples.md#comparing-the-two-gaps) differ. The present support bound can hold when the full column gap grows. Conversely, [independent blocks](projection.md#why-every-full-entry-is-needed) give a linear source, one forced miss and exponentially many indispensable full entries when the support bound is dropped. Only linearly many projected triples suffice there.

**What remains open.** This settles the structural question subject to review. The universal one-miss deletion bound, its redesign equivalents, unrestricted last-NOT deletion and a separating family all remain open. The historical equivalence reviews do not cover this proof. A concrete next test is whether every missed prime admits [projections hitting every opposite slice](projection.md#what-may-be-projected) for which a covering family at each minimal word has a bounded number of distinct positive deficits. Failure would limit that projection method alone.

## Attribution and search limits

* The selection principle is already in [Wahlström, version 2, Section 3, Lemma 3, p. 12](https://arxiv.org/pdf/2306.03605v2#page=12) ([SODA 2024 publication](https://doi.org/10.1137/1.9781611977912.31)). It preserves nonzero evaluations over a polynomial span by selecting actual rows. That result works on the explicit set. Here that set can be exponentially large compared with the supplied circuit. The new application to check is why the promise holds on activation, how the selected terms stay sound, and the binary circuit bound with mixed tables.
* [Carme et al., Theorem 4](https://arxiv.org/pdf/cs/0609015#page=11) ([conference version](https://doi.org/10.1007/3-540-45007-6_13)) use prime residuals in a canonical top-down tree automaton under a recognition hypothesis. The [shared mixed tables](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#building-the-tables-once) and [exterior calculation](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-exterior/proof.md#model-and-the-positive-part) supply the DAG accounting here. The new test is for a failed product in those tables.
* [Kardeş, version 1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) give the clipping comparison and fixed savings from a logarithmic allowance for increasing polynomial-size families. [Theorem 6.3](https://arxiv.org/pdf/2612.00464v1#page=13) has a separate class premise. The [Cslib transfer](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.html) allows a nonmonotone attached function. Neither is needed for the bound above.

**Priority remains open.** I searched the program and semantic indexes, including stale local vectors, and checked public sources on polynomial representative sets, restricted intersections, residual tree automata and negation budgets. The partial S2AG computer science snapshot is dated 2026-11-10 with citing years from 2020 and abstracts from 2018, Crossref mappings from July 2026 and arXiv metadata through 2026-12-25. I checked samples of references and citations under the preprint and published identifiers for the first two papers and under the Kardeş preprint. The representative-set DOI and the Kardeş preprint had no resolved local S2AG identifier. The automata record lacked a local S2AG reference list. The cited theorem numbers refer to the linked preprints. I did not rebuild the external Lean library.

## Verification and replay

At the repository root, use Lean 4.19.0 and Python 3. The imported Python controls in [common-wire](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/compiler.py), [pairs](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/checks.py) and [exterior](https://github.com/amcnamara/research-complexity/blob/bd274a3ab4be442df243c25e45dbdfcafd7b0113/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-exterior/templates.py) were compared with revision `bd274a3ab4be442df243c25e45dbdfcafd7b0113`.

```sh
here=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-two-labels
for file in basis circuits slices blocks
do
  python3 -B -Werror "$here/$file.py" || exit 1
done
(cd lean && lean --trust=0 -DwarningAsError=true "../$here/Basis.lean")
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```

[Basis.lean](Basis.lean) checks the finite selection, two-deficit identity, bound on the lists and local repair under the explicit slice and activation hypotheses. [Axioms and limits](proof.md#verification-boundary) separate this from the hand derivation of those hypotheses, the gate count and extensions. [basis.py](basis.py) checked all 65,536 families on four labels, preserving the 788,480 promised family-word answers and soundness everywhere. With the tested order, 5,307 families shortened and 8,826 off-promise true answers were lost. The [circuit replays](examples.md#reproducible-checks) compare both repairs on three fixed and 411 generated single-miss instances, plus seven parameter choices for the forced examples. [blocks.py](blocks.py) checks the growing-gap control. All these are author checks.
