# Evidence for the common-label comparison

**Finding for [promise](../../../../../../OBLIGATIONS.md).** The two possible locations of the mixed factor let a pair of identical matchings express xSAT. Even a writer with full access to both descriptions would have to produce certificates on the pair of empty predicates. This gives the two complexity-class consequences below. The unconditional obstruction is a tight cost theorem in polynomial decision trees and degree-bounded printed maps. It leaves unrestricted polynomial-size reductions open.

| Requirement on the output | Conclusion |
|---|---|
| Relabel the independent tuple using only the observed words, orientations and labels | Impossible at the two fixed root neighbours |
| Total polynomial witnesses for the bit | Equivalent to $`\mathsf{NP}=\mathsf{coNP}`$ |
| Such witnesses with signed sum one on every input | Equivalent to $`\mathsf{NP}=\mathsf{coNP}`$ and $`\mathsf{NP}\subseteq\mathsf{SPP}`$ |
| Graph with an arbitrary polynomial number of bits per vertex | Both conditions necessary, inverse maps with shared interior words still required |
| Graph with a polynomial bound on the distinguished path length | Equivalent to $`\mathsf{P}=\mathsf{NP}`$ |
| Adaptive polynomial questions on the explicit family with $L$ free name bits per side | Exactly $L$ total degree in the worst case |

Every comparison is deterministic with zero error on the promise. The complexity-class rows concern **uniform**, polynomial-time constructible outputs. For the first row the selector receives no description beyond its observations. For the last row observations can be arbitrary polynomials of the two full descriptions, and postprocessing on answers is unbounded. The [certificate proof](support.md), [free cases](boundary.md), [routing equivalence](routing.md) and [description costs](price.md) give the quantifiers and prices. The exponential probe count for oracle predicates in the last note is a separate comparison.

## Predictions and prior work

The initial record at `1384fe9127d8ed43de2476f093287773409913c0` preceded the comparison search. Prior exposure included the earlier label encoding and parallel product as their author, the sprint sources, Lee, Rubinstein and general closure results. The prediction was a conflict at the pair $(0,1)$ and at opposite pure signed counts. Inserting nonempty sets of detached paths should permit interpolation back to the disjoint case for limited degrees. The main alternative was direct inspection of an explicit OR. This proved to be a matching upper bound on the test family. The final construction keeps all the edges fixed, changing labels on an entire detached edge at a time.

Before the first literature comparison the stronger two-predicate interpretation and parity test were also recorded. The explicit xSAT precedent and the idea of requiring a witness on a rejecting history were then recognized. After that comparison the signed refinement and first-witness weighting were recorded before testing. There is no priority claim for xSAT, the total-search consequence, signed counts, the finite-field method or the clock construction.

* [Goldreich, TR05-018, Section 5.1](https://eccc.weizmann.ac.il/report/2005/018/download/#page=19) explicitly presents the Even–Selman–Yacobi result and explains the problem with uncertified off-promise queries. Theorem 5.2 assumes smart queries. The present matching pairs can be outside the promise. A valid endpoint or a checkable dummy still exists there. Theorem 5.3 discusses a different sufficient condition. The attribution to the original Theorem 4 follows the survey.
* [Megiddo and Papadimitriou, Theorem 2.1](https://theory.stanford.edu/~megiddo/pdf/papadimX.pdf#page=6) concern completeness in total search. The present argument needs only a bit and shows which signed sum a graph provides in addition. [Fenner, Fortnow and Kurtz, Definition 5.1](https://www.cse.sc.edu/~fenner/papers/gaps.pdf) fix the exact zero and one convention. Total signed witnesses do not merely require a zero balance of wrong answers. All such witnesses must be absent on the wrong side.
* The local public-history comparison pinned in [the certificate proof](support.md) uses the xSAT test for two feasible trials. The [prior product](https://github.com/amcnamara/research-complexity/blob/0eb6bbbcb294ec30b0b4eff356935c8220f2d589/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-parallel-labels/product.md) preserves the entire Cartesian product. Its support may be much larger than the intersection. The [earlier clock proof](https://github.com/amcnamara/research-complexity/blob/f9c7593b67faacd18dd9c38bc887abf8d06cfa9c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-completion/wiring.md) stores parity in the addresses. Here the data in those positions are independent block ORs, or move to single table entries with fixed wiring.
* The transcript lower bound uses the binary form of Chevalley–Warning. The precise finite-field statement was checked in Serre and in the [pinned Mathlib source](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/FieldTheory/ChevalleyWarning.lean#L162). The elementary binary proof in the price note is self-contained.

**Coverage limits.** Local lexical and semantic searches included disjoint NP pairs, xSAT, promise endpoints, signed certificates, GapP and Chevalley–Warning queries. The local graph warned of stale data. The academic graph reported S2AG CS through 10 November 2026, arXiv release 316 supplemented through 25 December 2026, and Crossref to arXiv through July 2026. Both citation directions were queried for the 1982 and 1984 Even–Selman–Yacobi records, the 2005 and 2006 Goldreich records, the Megiddo–Papadimitriou paper, the 1991 and 1994 gap-class identifiers, and `arXiv:1009.3764` with its journal DOI. Incoming links were sampled. The journal gap-class DOI did not resolve locally. Several records lacked outgoing links and references to older articles are incomplete. Web searches and primary texts supplemented the graph. The early editions of Chevalley and Warning were not audited. Priority for the precise refinements here remains open.

## Reproduction and coverage

Use the repository Lean 4.19.0 toolchain. `Support.lean` and `Routing.lean` use Std. [Degree.lean](Degree.lean) additionally uses Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The declarations `nonzero_collision` and `transcript_bound` report `propext`, `Classical.choice` and `Quot.sound`. Their hypotheses expose the two lists of restricted polynomials, the degree prices and agreement of outputs on equal replies. Decision-tree unrolling and the graph layouts are written proofs. The other two notes give their own axiom lists. These are author checks.

[check.py](check.py) constructs both source label circuits on two address bits and checks the full printed gates on every nonzero vertex. Across $`256^2`$ input pairs it finds one empty intersection, 510 singleton intersections and 65,025 double intersections. The two signed profiles stay constant. At each cap from one through eight it tests both output layouts for every setting of the first bank. This gives 4,096 path checks. The simultaneous Boolean subset transform checks every physical bit of the two map lists for each layout and cap, including names and truth tables. Headers are constant. Eight additional comparisons enumerate every word and compare all mutual edges with the single path at widths thirteen and fifteen.

```sh
D=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-support-intersection
# PACKAGES points to the .lake/packages directory with the dependencies built.
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$D/Support.lean")
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$D/Routing.lean")
(cd lean && LEAN_PATH="$(printf '%s:' "$PACKAGES"/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$D/Degree.lean")
python3 -B "$D/check.py"
node graph/github_math.cjs "$D"/*.md
```

**Refinement.** After testing the signed recurrence, the next prediction was that normalization on disjoint pairs could be removed. The [case split](boundary.md) proves this with a second argument. In both cases the proof applies to arbitrary uniform verifiers seeing the entire descriptions.

**Next decision.** If a signed verifier may choose freely whether to supply witnesses on disjoint inputs, does normalization on singleton intersections alone still imply a total zero-or-one GapP indicator for every NP language? The dead-input behaviour would have to be controlled without assuming either row of the case split.
