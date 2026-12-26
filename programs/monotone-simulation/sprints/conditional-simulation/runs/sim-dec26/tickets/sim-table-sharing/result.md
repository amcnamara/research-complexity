# When can local proof tables share wires?

**TABLE · reuse · candidate.** A sufficient test for deleting a whole suffix of NOTs is to count the distinct sets of possible sign conflicts reaching each physical gate. Equal requests can use the same predecessor wires. The largest individual request alone loses the total price, even with an increasing answer, a paid guard, and a small positive implementation of that answer.

## Consequence for the upper budget

Fix an increasing family with ordinary binary AND/OR and unary NOT size at most $`n^A`$ eventually. This is an assumption. For each sufficiently large length choose one such DAG and retain the first $q$ NOTs in one topological order. A source already within the requested budget needs no conversion. Otherwise use [the signed construction (5)–(7)](boundaries.md#propagate-one-choice-to-all-paths-with-the-same-request). Let $L$ count distinct pairs of a binary gate and its request after adding the history factors. If for constants $a,c$ depending only on $A$ we have

```math
L\le n^a,\qquad \max |R|\le c\log_2 n,
```

one circuit of size at most $`n^A+2n^{a+2c}`$ with at most $q$ NOTs computes the same single bit on the full cube. This charges the retained ancestors, NOTs, all consistency checks and all auxiliary table bits. The signs and pointers are fixed by the representation. There is no input-dependent menu. A constant bound on the size of each occurrence's request alone is enough by the counting bound (7).

For a growing saving this needs a family-specific representation satisfying the two inequalities with $`q\le\lceil\log_2 n\rceil-s(n)`$ and $`s(n)\to\infty`$, on the relevant lengths. Ordinary small size alone has not supplied it for the fixed K3 family or for native HC on triangular lengths. There is no change to the numerical budget comparison. The [selector control (8)–(9)](boundaries.md#a-selector-family-separates-the-two-quantifiers) rules out inferring this compiler's polynomial price from logarithmic request size per occurrence alone. It does not exclude other designs or other common signals.

## A gluing rule without signs

Here is the general form of [the serial closed-cover test](copies.md#model-and-a-gluing-test). Fix a positive proof DAG on actually available wires, and **one** language of complete proofs. Require the enabled existence bit to give the intended answer, or supply and charge the gates combining it with the retained answer. A proof chooses one tagged child at OR and both ordered children at AND. A column at a gate is the set of proofs accepted by one complete one-hole context there. Allow one copy of the root and any prescribed bounds on copies of other gates. Each copy retains one fixed child copy per slot. There is an exact criterion for the all-row rule.

* Give each gate a cover of its distinct columns by at most the allowed number of sets. At the root include the output column in its single set. For each set restrict the gate matrix to those columns and require at most $w$ prime rows.
* For each parent set and each slot, take the inverse images of its columns under filling that slot. At an OR insert the slot tag. At an AND also vary the sibling over **all** its proofs. The resulting child columns must fit into a single child set for that slot. An unused child with no contexts can use an empty set. A physical input may always be shared.

Indeed, any copying gives the sets of columns actually arriving at each copy. The proof sets are unchanged by copying, since a slot still has exactly one wire and the copy retains all proof alternatives. Conversely, wire each slot to the witnessing set. Inducting down the DAG shows that every actual column belongs to the chosen set. Projecting onto fewer columns preserves generation of rows by unions, so the prime count cannot go up. The standard row compiler now costs at most $`b'(w^2+w^3)`$ binary gates for $`b'`$ copied binary nodes, besides the inputs and final combination. Copying the positive syntax itself, if required, costs another $`b'`$. Independent choices of names for the matrices omit these predecessor constraints. The criterion is finite and need not be efficient to check. It imposes no necessity on circuits using other encodings.

## Separate adverse tests

| Data preserved | What can still change | Scope |
|---|---|---|
| [Every separate occurrence matrix up to permutations](blocks.md), same guard and same total function | Linear versus exponential numbers of compulsory reply signals. With a power-of-two cap all cutwise copy lower bounds hold with equality simultaneously. | Both prime directions on the displayed producer. The positive minimum is linear. |
| [Every pooled physical matrix up to independent permutations](copies.md), equal source cost | At cap $`2(p-t)`$ the identity list uses at most $`2^t`$ copies per layer. All optional adjacent swaps force $`p^{\Omega(t)}`$ somewhere for $`1\le t\le\lfloor\log_2 p\rfloor`$. | This prices the explicit certificate. Pairwise ORs allow polynomial sharing of its actual bits. Both answers have polynomial positive size. |
| At most $t$ [possible conflicts along each path](boundaries.md), full cost charged in three implementations | $`\binom pt`$ distinct signals at a common cut even if each use needs at most $`2^t`$ signatures. | For OR replies on the specified producer even a different sound covering language cannot bypass the diagonal. A positive redesign bypasses the cut. |

## Evidence, attribution and decision

The first two results are pinned at `9c392b76e4305ea4c4cb9a3c1ea979dcc6749edf` and `041ab6507bcd67c07b3e90663f4377c493263ecd` respectively. The [earlier mixed table transfer](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/result.md) prices a single deletion. The [later identification test](https://github.com/amcnamara/research-complexity/blob/24eb64053306e490d9bbf1b0deebc500b443f939/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/result.md) allows changes of guard. Our lower bounds do not address its unrestricted question. [The whole-suffix account](https://github.com/amcnamara/research-complexity/blob/40dc51975f6527fe5f706f35dcc53844c051370c/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-iteration/suffix.md) already avoids multiplying separate step prices. The additional test here uses signed literals to specify a composable shared state directly from the chosen source.

Prior ingredients include [Carme et al., DLT 2003, extended version, Theorem 2](https://arxiv.org/pdf/cs/0609015v1#page=7) on prime residuals, [Glaister and Shallit, 1996, Theorem 1](https://cs.uwaterloo.ca/~shallit/Papers/nfa.pdf#page=2) on distinguishable pairs, [Fuhrer and Nowick, OPTIMIST, `2.1](https://www.cs.columbia.edu/~rmf/optimist.pdf#page=2) on closed covers and [Jukna, 2020, Theorem 2](https://arxiv.org/pdf/2012.10976v1#page=7) on negative erasure. The copying comparison, the signed request criterion and the scope of the counterexamples are deductions here. The local search included program evidence, historical and semantic matches, and academic metadata through 25 December with partial S2AG citations through 10 November 2026. The residual-automaton searches included both arXiv and DOI records. Outgoing references were incomplete, the legacy vector index was stale and two lengthy full-text searches were stopped after direct retrieval. Priority is open.

Run `python3 -B blocks.py`, `python3 -B copies.py` and `python3 -B boundaries.py` here. The linked notes report finite coverage and pinned Lean commands. [Projection.lean](Projection.lean) and [Boundary.lean](Boundary.lean) check the local lemmas named there. The full results are hand proofs without an independent verdict.

**Next decision.** A useful family-specific test would bound the number of distinct requests after identifying equal restrictions of the same internal proof support. An estimate on widths alone must survive (9). A proof about explicit copies must also survive the shared pairwise OR construction. Neither a universal extra hypothesis nor a new lower bound for K3 or HC follows from these examples.
