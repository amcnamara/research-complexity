# Shared gates and the cost of refuting an orientation

**Candidate for [uniform](../../../../../../OBLIGATIONS.md).** A miss always has a small circuit. Given the joint verifier output, add one NOT. Sound, polynomial-time checkable proofs of **all specified misses**, even with arbitrary extra proof bits of polynomial length, exist exactly if $`\mathrm{NP}=\mathrm{coNP}`$. Deterministic polynomial-time finding and checking of those proofs is equivalent to $`\mathrm P=\mathrm{NP}`$. A designated forced query under its promise and the choice of a coordinate for a whole length require separate analyses.

| What has to be supplied | Result and hypotheses |
|---|---|
| Gates for a specified transcript | [One additional NOT](local.md#the-representation-changes-the-result) works precisely on failure. It can be printed without deciding failure. One also has the predicted-fibre circuit. |
| Soundness on mixed as well as forced inputs | [Checking](local.md#three-verification-statements) is $`\mathrm{coNP}`$-complete on an ordinary graph family where every nonzero name is valid. The example permits complementary requests, a true auxiliary fixing a word and arbitrary mixing. Even checking a submitted circuit on an already known forced miss is complete. |
| A label under a supplied forcing promise | A valid witness of the other colour refutes the opposite label on that promise. It does not certify absence of that opposite colour on unrestricted queries. |
| One coordinate for the whole length, given two fixed programs with at least one correct throughout each length | [The failure languages](length.md) are precisely disjoint tally $`\Sigma_2^{\mathrm P}`$ pairs up to common polynomial padding on the easy subdomain. All predicates are admitted. Universal polynomial-time choice would imply $`\mathrm E=\mathrm{NE}`$ and hence [efficient simulation of all propositional proof systems by one](comparison.md#primary-comparisons). |
| A proof of some failure at the length | [Proof requirements](proofs.md) differ for an abstract assertion, a joint list and a marked query. With deterministic finding **and** verification required for all fixed menus on this subdomain, lists and marked queries are equivalent. A variable menu parameter paid as input instead gives ordinary second-level completeness for failure. |
| Tests unchanged on equivalent predicates, with room for same-length exception lists | [A positive result](invariance.md) gives a direct short check for some failure with polynomially many invalid names. Logarithmically many suffice for uniform finding with polynomially enumerable graphs and invalid names. Polynomially many already realize all disjoint tally $`\mathrm{NP}`$ pairs. |

## What changes for the full pair

The [parent example](https://github.com/amcnamara/research-complexity/blob/58993f26b86f6bc2466f4e1cef4517f77de63f77/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-orientations/orientation.md) charged distinct multilinear monomials after substitution. No such bound survives counting the actual gates. Use one shared tuple within each printed predicate and independent tuples across distinct external requests. No common answer on different mixed queries is assumed. A joint semantic separator still requires a failed request somewhere, even if the circuit interleaves arbitrarily many checks.

There is one uniform separator for every predicate on the low-bit subdomain, namely evaluation on a known valid witness. Our global lower implications concern the demand to orient the **given tests** consistently over a whole length. Under nonemptiness of the full two-test premise, universal orientation of full coordinate menus is [equivalent to polynomial separability of all the indicated tally pairs](length.md#full-domain-consequences-and-advice). The forward argument first obtains a uniform separator and uses it for the common fallback. It supplies no unconditional full menu. One advice bit per length, unrelated choices on different restricted tests and one deterministic program on every explicit promised input are different guarantees. No unrestricted separation or advice removal is claimed. The number of endpoints is unbounded.

## Verification

Run from the repository root with the pinned sibling math checkout.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-calibration
bash "$ticket/replay.sh"
python3 -B "$ticket/checks.py"
node graph/github_math.cjs "$ticket"/*.md
```

* [Lean](Failure.lean) passed the [pinned replay](replay.sh) with Lean 4.19.0, trust level zero and warnings as errors. `complement_iff` uses no axioms. `all_nonzero` uses `propext`. `exception_iff` uses `propext` and `Quot.sound`. The remaining seven printed declarations use `propext`, `Classical.choice` and `Quot.sound`. These include `joint_iff` for a family of arbitrary predicates and tags, `realized` for the existential-universal row, `menu_iff` and `shared_across_lengths`. The abstract types do not certify encoding, clock or complexity bounds.
* [Python](checks.py) checked $`2{,}097{,}152`$ truth-table cases over two two-bit words, including the fixed auxiliary. The tiny printing used $128$ distinct $801$-bit frames. Of $`1{,}640{,}448`$ one-bit changes across the matrix pairs, $`4{,}224`$ were new valid templates. An initial expectation that all changes would fail was wrong because the selection bits themselves can change. The corrected test compares against the entire independently enumerated set of eight templates for the current pair. It checked $207$ disjoint and $49$ overlapping pairs, $`131{,}072`$ subset tests and $`262{,}144`$ forced-function and matrix cases for the larger invalid set. These are finite consistency tests.
* [Comparisons and exposure](comparison.md) record prior results, sources and gaps. The uniform printers, reductions and costs are written proofs. Independent review and priority remain open.

**Decision.** The proofs above settle the physical-size transfer question to the stated equivalences and justify handback. A distinct next test is whether evaluation-only programs can still certify some failure when a log of invalid exceptions would **exceed** the entire predicate capacity. Resolve it by a same-length replacement argument or by realizing a higher failure class while keeping evaluation access and every fitting predicate. The first missing step is a short verifiable replacement at that very length. Ordinary padding can change both replies.
