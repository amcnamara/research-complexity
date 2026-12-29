# Decision and replay

**Candidate on [sharing](../../../../../../OBLIGATIONS.md).** With fixed locality and a nondecreasing logarithmic cap, polynomial-size unrestricted separators and polynomial-size joint choice circuits are equivalent. The cost counts physical gates after arbitrary sharing and redesign. Exact smaller odd counts, absence of the true count from the input, and completely free replies on mixed rows are part of the claim. There is no claimed unconditional superpolynomial lower bound on either optimum.

| Scope | Finding |
| --- | --- |
| [Arbitrary Boolean DAGs](transfer.md#domains-prices-and-the-width-change) | At input width $m$ and numerical cap $R$, use at most $O(m^3R^5 16^R)$ parallel copies at locality two, with auxiliary cost polynomial in the two print lengths and $2^R$. At logarithmic cap the target vertex width can be linear. |
| [Cap at the new width](transfer.md#domains-prices-and-the-width-change) | The target must cover the original count. Any polynomially bounded sufficiently large width with adequate cap suffices. For isolated spikes in an arbitrary big-O schedule this gives a comparison to a shifted or enlarged cap. Equivalence for every individual irregular schedule remains open. |
| [Advice and margin](advice.md) | The odd-sum correlation can be as small as $2^{1-t}$ up to the distance slack. An explicit alternative uses more calls, still polynomial at logarithmic cap, and supplies the common-length list condition for removing logarithmic advice from a clocked separator. |
| [Limits on label observations](limits.md) | Beyond logarithmic cap no polynomial number of legal Boolean label replies and polynomial number of membership tests suffices on all prints. The adverse family has an easy head under full access. |
| [Physical reuse](transfer.md#what-transfers-to-sharing) | The same polynomial criterion transfers to minimum deletion losses for jointly chosen prefixes on the easy red slice. It does not require a common choice after redesign. True existential bits are separate. |

## Comparison and exposure

I wrote the [fixed-three comparison](../bit-three-prefixes/unrestricted.md) at `424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b` and the earlier one-terminal and prefix-cost arguments. I had also seen the selection, joint-answer and label-compiler proofs. Before making comparisons on this extension, I recorded the prediction that an exponential-in-cap Boolean family should suffice, the risk that the old compatible-tuple scan would already exceed polynomial size, and the need to test both adversarial counts and the cap at the new width. The first prediction of directly compressing the symbol alphabet did not by itself provide an efficient way to find a compatible tuple. The odd-sum proof avoids any enumeration of those tuples. The sharp margin test followed the transfer.

Use the starting tree `d9029b517012f07393cfdd16d98b12d1b914647b` for these earlier project comparisons unless noted.

* [The earlier circuit result](../bit-three-prefixes/unrestricted.md#turning-independent-mixed-replies-into-one-word) uses a polynomial-size scan over symbol triples and gains constant agreement. For fixed three its $O(m)$ copy count remains better. Here the true count can change within the promise and the replies need not determine it.
* [The compiler](../bit-agreement/two.md) at `b986bfa61e7b6d0555982b68efde59e1a41b0185` and the [variable print accounting](../bit-three-prefixes/printing.md) give the original endpoint bijection at linear width in the label and proposal circuits. The proof uses that bijection even on mixed images. [Unary prefix costs](../bit-prefix-loss/loss.md#locality-one) use the same affine incidence systems as the unary observation in (1).
* [Selection](../bit-selection/observations.md#covering-argument-and-exact-costs) obstructs unlimited queries on a family with exponentially many answers. [Joint answers](../bit-joint-answers/rule.md#exact-finite-decoding-cost) uses a hitting number after all possible questions and does not charge for a full transcript search. Here the number of labels is itself bounded, right down to superlogarithmic caps. The hidden data banks differ from those product examples. The labels may be arbitrary vertex functions in the lower bound. The positive transfer pays for actual circuits.
* [Uniform padding](../bit-uniform-padding/majority.md) uses bounds on polynomial evaluations for fixed lists in a different model. The [published alignment note](../../reports/2026-12-29-060248-alignment.md) at `2a785879b4886536b4a8fb0e5a8c6d88a24d0985` came to my attention after the circuit proof. The common-length advice deduction in [the supplementary accounting](advice.md#relation-to-advice-per-printed-length) uses that observation. Neither a uniform generator nor a clocked machine is assumed in (1).

## External inputs and priority

* **Established coding theorem.** Guruswami and Sudan, [STOC 2000 publication](https://doi.org/10.1145/335305.335327), [conference manuscript, Theorem 8](https://people.csail.mit.edu/madhu/papers/2000/concat-conf.pdf#page=5), and [full manuscript, Theorem 7](https://people.seas.harvard.edu/~madhusudan/papers/2000/concat-full.pdf#page=13). The numbering differs. Both Section 5.2 statements give the no-erasure specialization used in [the transfer](transfer.md#standard-list-theorem-and-its-cost). The outer code uses all field points, the binary inner code uses all linear forms, and the inverse margin is polynomial in the block length. The proof here adds the signed average across odd sums, the injective marked blocks and the physical comparison.
* **Established polynomial reconstruction.** Sudan, [1997 publication](https://doi.org/10.1006/jcom.1997.0439), [author manuscript, Theorem 5](https://people.seas.harvard.edu/~madhusudan/papers/1996/reeds-journ.pdf#page=8) and the deterministic option at the end of Section 2. The ordinary distinct-pair result suffices for the alternative with larger field. Repeated first coordinates are allowed. The cited deterministic polynomial dependence on field order is charged.
* **Related combinatorics.** Stinson and Zaverucha, [Definition 1.2 and Section 3](https://cs.uwaterloo.ca/~dstinson/papers/shfv3.pdf#page=1), [2008 publication](https://doi.org/10.1109/TIT.2008.921887), for the separating-family convention and counting approach. The elementary estimate here includes arbitrary smaller sets and is only an informational converse when decoding work is free. The [2003 list-decoding comparison](https://doi.org/10.1109/TIT.2003.810630) concerns identifying a contributor to a word assembled coordinate by coordinate. Its definition of traceability is stronger than just listing proposals and using independently priced verification. The latter comparison was available only in indexed excerpts. It is not a premise.

Searched the programs and cumulative indexes semantically and by operation for binary agreement, growing choice, coherent selection, label observations, and Hadamard and polynomial list bounds. Some local graph and DOI vectors were stale. The comparisons above use the original published notes. Offline sources included S2AG CS v2 dated 2026-11-10 with restricted citation years, arXiv 316 with updates through 2026-12-25 and Crossref-to-arXiv through 2026-07. Title searches included binary list decoding, separating codes, concatenated codes and list identification. Both-direction citation checks used the four DOI records above, with sampled incoming results and sparse or missing older outgoing references. No matching separate arXiv versions of the principal coding results were resolved in this pass. Web searches included the authors' texts, binary separation, agreement from a bounded number of witnesses and list recovery. The external theorems were consulted as published results, without independent formal verification. Priority for the combined comparison remains unresolved.

## Verification

* [Odd.lean](Odd.lean) proves `column` and `one_sum`. For arbitrary finite position and index sets it sums the products of signs and obtains one subset whose total score is at least the number of unanimous positions. It assumes agreement only at those positions. The linear code interpretation, number of unanimous positions and extraction of a marked block are on paper.
* [Common.lean](Common.lean) proves `shared`, `missed` and `lower`. Pairwise compatibility for each Boolean label gives a common reply vector. With disjoint answer sets a union of too few proposals must miss some row, even when the union depends on that whole vector. The sampled choice of a disjoint family, tree accounting and bank realization remain on paper.
* All five reports list `propext`, `Classical.choice` and `Quot.sound`. The Lean version is 4.19.0 with the sibling mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Neither formal file assumes a complexity separation. None of the checks formalizes the full circuit comparison.
* [Sign tests](signs_test.py) check 2,026 legal columns, 5,050 symbol arrays including 2,902 with repeats, 1,640 marked odd sums and 4,166 width-cap pairs. [Margin tests](margin_test.py) check 4,572 collections with an independent bit and 5,460 integer threshold choices. These are finite identities.
* [Bank tests](blocks_test.py) compare full truth columns for both compositions on 4,352 small prints with variable data and enable flags. They also check all 4,096 Boolean labellings of the union in the 3-, 5-, 7-answer example. The tests use only synthetic tables and arithmetic. They do not implement endpoint selection or the published coding procedures.

From the checkout root run

```sh
set -e
T="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-growing-choice"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for f in Odd Common; do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$T" "$T/$f.lean")
done
for f in signs blocks margin; do
  python3 -B -Werror "$T/${f}_test.py"
done
node graph/github_math.cjs "$T/"*.md
node --test graph/test_markdown_math.cjs
```

**Next decision.** In the same fixed-label comparison, can the $4^R$ informational scale up to polynomial factors be achieved by a charged joint DAG, allowing only a polynomial number in $m,R$ of final word tests? The present $16^R$ term and the number of probes after listing leave a gap. Extending to faster-growing caps by a polynomial comparison would require exploiting more than such replies and tests. An independent issue is how to avoid the width increase at a sparse spike of the cap. Neither question can be settled by treating a label call on a larger out-of-cap graph as forced.
