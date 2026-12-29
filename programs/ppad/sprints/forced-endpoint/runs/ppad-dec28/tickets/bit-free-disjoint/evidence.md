# Does a free disjoint case remove the signed obstruction?

**No.** The signed-verifier condition is equivalent to $`\mathsf{NP}\subseteq\mathsf{SPP}`$. It already suffices to have one polynomial signed sum equal to the correct bit on singleton intersections, with unrestricted integer values elsewhere. The induction uses the pair of branch weights $1-a,a$ formed from the red sum $a$. Even when the original verifier supplies no terms, these new weights add to one. The proof never treats their individual terms as correct witnesses.

* [The affine proof](affine.md) establishes the equivalence and charges the complete matching descriptions and signed transcript codes.
* [Coverage and normalization](policy.md) give an exact test for prescribed subsets of disjoint inputs. A new verifier can retain the old words under projection and preserve the net sign above each of them on both free cases.
* [The previous boundary](https://github.com/amcnamara/research-complexity/blob/8e4761553620df2e007de65dbb42297246a7549f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-support-intersection/boundary.md) identifies the separate role of totality. Coverage on every disjoint pair still yields $`\mathsf{NP}=\mathsf{coNP}`$. The present proof uses no such coverage and gives no class separation. A graph with a valid source always supplies another endpoint, so the [routing question](https://github.com/amcnamara/research-complexity/blob/8e4761553620df2e007de65dbb42297246a7549f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-support-intersection/routing.md) remains stronger in its requirements.

## Tests that distinguish the hypotheses

A dead pair may carry three positive red witnesses. Thus using the original red sum directly against a fixed empty predicate can give three where zero is needed. A pair of live children might carry no terms. Then taking the two actual child weights loses the unit value when both child indicators are one. Neither example affects the complementary-weight calculation.

There is also a limit to extending the argument to other reductions. Suppose a transcript repeats one free query and returns the XOR of its two replies. Every consistent completion gives zero. Giving the two occurrences independent branch choices with weight $a=2$ on one and $1-a=-1$ on zero gives XOR weight $2a(1-a)=-4$. Completion-based reductions can cache the first response to avoid this. Here the local identity holds for **any** integer at every occurrence since both child indicators coincide at a free node. Thus even occurrence-dependent free values are harmless in the displayed tree. No conclusion about a general uncached transcript follows.

[check.py](check.py) checks synthetic trees and finite lists. At each of three internal nodes it takes every list of up to two signed bits, plus two three-term cancellation lists and the two lists of three equal-signed red terms. It tests all sixteen settings of the four leaves. Local constraints retain 74,050 trees satisfying the scalar rule, of which 39,550 also meet the actual signed witness rule. It sums over all 49 length-two codes per tree, including rejected slots. Among trees meeting the actual witness rule and having a dead node, 117 always lack terms there, 16,608 always have terms there, and 1,800 show both behaviours within one tree. A depth-three example includes a live root, termless dead inputs, negative and positive false counts, and cancellation. The script checks the repeated-query control too.

The second finite test covers both singleton supports, both free supports, all old lists of up to three terms of either sign subject to singleton soundness and existence, and all eight choices of an optional cancelling pair in each of the three indicator lists. In 1,584 cases it checks the retained copy, the allowed signs, the exact group weights and the singleton total. These are finite falsification tests.

[Affine.lean](Affine.lean) checks the full signed sum abstractly, including the constant symbol. [Policy.lean](Policy.lean) checks the signed products and first-word calculation. In the latter, `retain` reports no axioms, `tag_safe` reports `propext`, and `tag_sum`, `free_sum` and `forced_sum` each report `propext`, `Classical.choice` and `Quot.sound`. The former's axiom list is in [the proof](affine.md). Uniform compilation, bit costs, complexity-class quantifiers and policy language implications are written arguments. These are author checks with no independent review credit.

```sh
D=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-disjoint
# Lean 4.19.0, Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b.
# PACKAGES points to the .lake/packages directory with dependencies built.
for file in Affine Policy
do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PACKAGES"/*/.lake/build/lib/lean)" \
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$D/$file.lean")
done
python3 -B "$D/check.py"
node graph/github_math.cjs "$D"/*.md
```

## Prediction, prior methods and remaining question

The starting revision was `70e67132221ab33206ec8d426c2648dc9089e5f5`. Prior exposure included writing the preceding support comparison and its open question, the earlier agreement and product arguments, Goldreich on xSAT, Megiddo and Papadimitriou, and Fenner, Fortnow and Kurtz on SPP. The initial prediction was that a policy mixing false positives, missing terms and cancellations would defeat both previous direct tests. The first proposed response involved witness-existence predicates and restriction paths. Before the new comparison search, the complementary weights and their signed expansion were recorded. They settle the implication directly, without having to detect the verifier's policy. The stronger preservation property was recorded before its separate tests.

[Goldreich, Section 5.1, Theorem 5.1](https://eccc.weizmann.ac.il/report/2005/018/download/#page=19) gives the xSAT precedent and cites Even, Selman and Yacobi, Theorem 4. [Fenner, Fortnow and Kurtz, Theorem 5.5 and Corollary 5.8](https://www.cse.sc.edu/~fenner/papers/gaps.pdf) give complementary transcript products and closure under Turing reductions for total SPP languages. There the oracle gap is Boolean everywhere. The free-case argument here needs the equal-child calculation for non-Boolean gaps. The closest comparison is [Miloschewsky, Podder and Rudolph, arXiv v1, 7 September 2026, Lemma 3.6 and equation (5), p. 10](https://arxiv.org/pdf/2609.07945v1#page=10). In proving a hierarchy result they already substitute arbitrary integers for off-promise queries after multilinearizing the transcript. It is a preprint for this comparison. The local induction is a direct specialization of that method to the two-child truth table. The endpoint equivalence, projected sign preservation and coverage policies are derived here. Priority is open.

Local semantic and lexical comparisons included xSAT, PromiseSPP, GapP, signed certificates, Turing closure and earlier-witness tests. The local graph flagged stale data. The offline academic graph reported S2AG CS through 10 November 2026, arXiv release 316 with metadata through 25 December 2026 and Crossref to arXiv through July 2026. Both reference and citation directions were queried for the 1984 promise paper, Goldreich's survey, the 1991 and 1994 gap-class identifiers and the September 2026 arXiv identifier and DOI. Incoming links were sampled. Several older reference lists were empty. The 1994 journal DOI did not resolve locally and the recent preprint lacked incoming links. Web searches and primary texts supplemented the index. Editions and priority were not exhaustively checked.

**Next comparison.** The construction may use many cancelling copies. A distinct question is whether a polynomial bound on the number of copies of any old word can preserve both singleton normalization and the free-input group weights. The present polynomial bound is on the length and checking cost of an individual code.
