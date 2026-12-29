# How many accepted copies does normalization need?

**Handback for [promise](../../../../../../OBLIGATIONS.md). Candidate proof, awaiting independent scrutiny.** There is an exact counting condition. For every NP language the indicator must be a difference of two $`\#\mathsf P`$ functions whose **sum** is polynomially bounded on all inputs. Ordinary $`\mathsf{NP}\subseteq\mathsf{SPP}`$ controls only their difference. The implication from that hypothesis alone remains open here for ordinary machines. [An oracle construction](oracle.md) separates the two requirements relative to one shared oracle.

## What changes for uniqueness and common labels

[One fixed verifier](pairs.md) suffices for the necessary condition. Its words are all actual same-label pairs, signed by the product of the endpoint divergences. On either singleton side the family has **one accepted word**, a source paired with a sink, and its sign is negative. On the disjoint control there are no words. On doubly mixed inputs the same pair remains and the other colour can have exponentially many cancelling terms. Every accepted tag must still present an old pair. There is no recognition of a special input syntax by this verifier.

On this family the net above that one printed pair must be $+1$ when an arbitrary NP predicate has no witness and $-1$ when it has a witness. A quadratic construction on signed pairs recovers the indicator. The bound on accepted tags controls the number of terms in this extraction. For the same unique-pair test with a positive sign, the unchanged old list already works. Uniqueness of the common pair alone therefore misses a sign requirement. Neither example requires a unique endpoint in each graph.

| Requirement | Consequence established here |
|---|---|
| Polynomially many passing tags per old word | [Exactly the two bounded counts](counts.md), even when other words on a free input are unrestricted in number |
| Limit only on singletons with exactly one actual pair, using the complete pair list | [Equivalent](pairs.md) to $`\mathsf{NP}\subseteq\mathsf{SPP}`$. Three accepted slots are sufficient and can be necessary there, with full per-word weight preservation on mixed inputs |
| Polynomial time enumeration per word | Equivalent to $`\mathsf P=\mathsf{NP}`$, and three accepted slots then suffice |
| Only the earlier exact net, unlimited accepted count | [Previous construction](https://github.com/amcnamara/research-complexity/blob/111474074569d51c9e83045351e87a6282a00c4b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-disjoint/policy.md) from $`\mathsf{NP}\subseteq\mathsf{SPP}`$ |
| Shared membership oracle including gates in the labels | SPP containment can hold while every correct transformation on the unique-pair family exceeds $`2^{\lfloor n/7\rfloor}`$ accepted tags above the single fixed pair infinitely often, for raw arity $n$ |

The [general proof](counts.md) also separates the roles of the free inputs. Two known words let either free policy alone imply the counting condition. With actual common pairs the disjoint case is empty and the lower extraction uses mixed preservation above the known pair. The upper construction directly enforces both policies and needs at most four bounded indicator lists in addition to the distinguished copy. The word predicate is uniform and exact, with polynomial time per candidate, canonical polynomial length and no randomness. The [oracle argument](oracle.md) handles adaptive requests for complete lists by considering the first differing reply. That strengthening locates the obstruction even when the consumer is given more information than a net count.

**Boundary and next decision.** This changes the condition for a signed witness transformation. It supplies no routing of those witnesses into one graph and no ordinary separator lower bound. In the oracle, keeping the singleton cost at three forces the exponential count on **mixed inputs** infinitely often. The single-pair construction establishes that this singleton cost is achievable. A distinct next test would require only the **global** old net on mixed inputs, still bounding accepted copies per actual pair everywhere and retaining signs on distinguished words. For the [explicit family](pairs.md), can weight move to the exponentially many opposite-colour pairs and avoid the two bounded counts? The extraction here uses the individual baseline contribution. This question concerns the complete actual pair list, since the general two-word test already needs only a global total.

## Exposure and proof history

I wrote the [previous normalization](https://github.com/amcnamara/research-complexity/blob/111474074569d51c9e83045351e87a6282a00c4b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-disjoint/policy.md) and the [matching comparison](https://github.com/amcnamara/research-complexity/blob/8e4761553620df2e007de65dbb42297246a7549f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-support-intersection/support.md) and had seen the gap-class definitions. Before comparisons I recorded the two bounded counts, the two positive words with an optional second colour, the factor of two for one negative word and the predicted enumeration consequence. The initial upper bound used products. Applying the hypothesis directly to compound predicates gives the linear bound and a restricted monotone slot lower bound.

The first oracle prediction used half-full coding blocks and a proposed approximation argument. I replaced that route with a shared ordering and a finite reversible count. The adverse test is changing a hidden pivot even when an accepting computation was selected after seeing the answers. Only the recording world's observations are held fixed. The uniqueness refinement was recorded before testing the gated edges and port signs. I then tested the predicted asymmetric cost with an explicit opposite-pair certificate, so that no auxiliary code survives when the other label is absent. This work carries no independent review credit.

## Comparison and priority

* [Fenner, Fortnow and Kurtz, *Gap-Definable Counting Classes*](https://www.cse.sc.edu/~fenner/papers/gaps.pdf), Definitions 5.1 and 5.2, Theorem 5.9 and its following corollary, supply the definitions and the equality of Gap-Few and SPP. A polynomial bound on the absolute gap there permits large opposing counts. The integer pair identity in this work is the degree-two special case of the usual binomial operation on gaps. The use here also bounds the number of passing pair codes.
* [Beigel, *On the Relativized Power of Additional Accepting Paths*](https://www.cis.temple.edu/~beigel/papers/ukp-structures.html), author abstract, gives oracle separations including FewP strictly below NP. That separation alone would not exclude Few postprocessing or ensure SPP containment at the same oracle. [Fenner, Fortnow, Kurtz and Li, *An Oracle Builder's Toolkit*](https://www.cse.sc.edu/~fenner/papers/toolkit.pdf#page=26), Section 6, studies generic oracle collapses including FewP and SPP. Our finite extension argument instead needs to make NP indicators available while defeating complete bounded lists.
* I checked the abstract and scope of [the work on iterative constant-setting](https://arxiv.org/abs/2109.14764), [*Bit-counting complexity classes*, version 3](https://arxiv.org/abs/2606.04406v3) and [*Linked Fates*, version 2](https://arxiv.org/abs/2606.20399v2). These leads concern ambiguity, properties of an accepting count and collapse thresholds. I use no separation or collapse from them.

The searches covered the program and cumulative index by counting, bounded ambiguity, sparse acceptance, GapP, FewP and oracle terms, using lexical and semantic matches, plus the offline scholar index and current primary-source searches. The local graph warned of staleness. Snapshots reported S2AG CS v2 dated 2026-11-10 with limited citing years, arXiv 316 through 2026-12-25 and Crossref to arXiv dated 2026-07. I sampled references and citing records in both directions for the 1991 gap, 1989 accepting-path and 1993 toolkit conference identifiers and the three arXiv leads, including the indexed [journal version of the constant-setting work](https://doi.org/10.1145/3652851). The [1994 gap](https://doi.org/10.1016/S0022-0000%2805%2980024-8) and [2003 toolkit](https://doi.org/10.1016/S0890-5401%2803%2900018-X) journal lookups had no local node under the queried identifiers. Some older reference lists were empty. The author copies supply the locators used above. Conference and journal versions were not fully reconciled. **Priority remains unresolved**, including for the oracle combination.

## Verification and replay

From the checkout root with the pinned Lean toolchain and Mathlib build available, run

```sh
set -e
D=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-bounded-tags
PACKAGES="$HOME/Workspace/math/.lake/packages"
for file in Counts Pairs Oracle
do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PACKAGES"/*/.lake/build/lib/lean)" \
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$D/$file.lean")
done
python3 -B "$D/check.py"
node graph/github_math.cjs "$D"/*.md
```

Lean 4.19.0, Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Every printed axiom set was contained in `propext`, `Classical.choice` and `Quot.sound`.

* [Counts.lean](Counts.lean) checks length and sign sums of accepted lists, the least word, the pair polynomial and the slot inequality. The indicator hypotheses and the interpretation as polynomially checkable strings are external.
* [Pairs.lean](Pairs.lean) checks mutuality for the active and inactive blocks, the complete classification of shared pairs, uniqueness, the opposite label test and the signs in the negative example. Its printed theorems use only `propext`.
* [Oracle.lean](Oracle.lean) checks the finite injection implication, path replay and divergence for deterministic decision trees, and an injection of first changed replies into a common table. Instantiation by the oracle blocks, invertible moves, transcript and clock bounds, and the infinite construction are written proofs.
* [check.py](check.py) tests 48 slot cases and 162 signed pair identities. It enumerates 2,224 graph and label cases through three witness bits, including disjoint controls, both colours, all truth tables at those arities, the sign controls and the singleton-only correction. Over 13,824 samples with three orders of size four it checks 191,808 reversible moves on a scaled example with a dependent second block. These are finite regression tests. They do not simulate the entire oracle or establish class containments.

The claims are structural. The ordinary equivalence, the restricted cost variant and the oracle result are separate from novelty, independent review, and any theorem about graph realization.
