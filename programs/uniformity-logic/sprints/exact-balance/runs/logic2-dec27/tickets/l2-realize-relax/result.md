# What a linear test can exclude at an actual clock query

REALIZE · `logic2-dec27/l2-realize-relax` · [realization](../../../../../../OBLIGATIONS.md) · candidate hand proofs

**Every sufficiently large scheduled query passes.** This includes all syntactically valid rejections. The result concerns any fixed necessary Presburger condition on integer ball counts and fixed finite auxiliary data. It assumes the [published CLOCK format and schedule](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) and [the specific one-exception recoding](https://github.com/amcnamara/research-complexity/blob/9cc336398f368b23c8dfb307558b8d3d1aaa77ef/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize/clock.md). All statements about impossible graphs depend on the exact yes and no equivalence at each prescribed size.

Use one finite simple undirected graph of maximum degree three and the exact histogram of induced unmarked closed balls, with all internal edges and no boundary labels. Truncate at smaller radii, as in [LOCAL, equations (1) and (2)](https://github.com/amcnamara/research-complexity/blob/ffd4e12cc5978e57a0695355a13ec0215f432408/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local/radius.md). The recoding replaces the score requirement **for existence at the same size** with a fixed allowed list and one type capped at one. Each actual positive witness has exactly one such occurrence. The tests here can insist on that equality. Reject size zero.

## What the quantifiers buy

| Necessary condition | Consequence |
|---|---|
| Some passing tuple at each yes size. Fixed Presburger formula, even with coefficients polynomial in the sole clock index. | [Every late index passes](residues.md). Among all valid triples at each word length the lower limit of the false positive fraction is at least one third. The accepted indices contain arbitrarily long consecutive blocks, since an initial halt and a zero deadline exponent leave the payload unconstrained. |
| Every genuine histogram extends to a passing tuple. Ordinary fixed Presburger constraints. | [At every late rejection](inventory.md) one can give a passing integer submultiset of an actual larger graph's balls with the same support and arbitrary fixed capped counts, within constant total error of proportional counts. A finite table and affine increments also give explicit passing histograms without the larger graph as input. |
| Joint truth of bounded-height affine comparisons and fixed congruences on a tuple of bounded active dimension. | [A single transferred tuple](signs.md) preserves all the signs. The threshold is independent of the number of comparisons. The much larger genuine graph pays for the common period. |
| All-size necessity at each level, with exponentially many active local types in the radius and at most exponential coefficient height. | [Failure extends to a small constant times the double logarithm of the size](radius.md), including reverse counts and parity for induced overlaps of pairs. The support bound uses the canonical square histories. Other multiplier tilings can have different complexity. Arbitrary size-dependent constants or unrestricted growing quantifiers evade this inference. |

The first result improves the [previous two-word obstruction](https://github.com/amcnamara/research-complexity/blob/b3b4de5400fc87c1ace51c64e005729749f1720b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize/obstructions.md). It applies at actual timer and square sizes. In particular, adding those exact arithmetic fields as fixed polynomials of the index does not rescue the test. The proof checks powers of two, odd factors, word-length parity and the unary deadline. The same failure occurs for an easy initial-state test. [The two promise examples](residues.md#within-reduction-images) show why soundness restricted to a particular hard image needs a separate argument. The conclusion supplies no lower bound for unrestricted unary size decision.

## Coverage and review

The [earlier compiler review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) and [conditional universal review](https://github.com/amcnamara/research-complexity/blob/094b6e5328474ac2c8a4dad5bc922814bd8c9f4c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-review/review.md) concern premises. The latter's alternate framing is not used for the residue count. The [DECIDE interval construction](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/fields.md) uses the same placement of a free field for a different observable, the error of prefix counts.

[Ginsburg and Spanier, Theorem 1.3](https://msp.org/pjm/1966/16-2/pjm-v16-n2-p09-s.pdf#page=5) supplies effective semilinearity. [Bogart, Goodrick and Woods, Theorem 1.15](https://arxiv.org/pdf/1608.08520v2#page=6) supplies one-parameter periodicity and selection. Compare [effective elimination, Theorem 2](https://arxiv.org/pdf/2506.23730#page=3) in the stated expanded language. None of these results is being claimed here. The new deductions use the code-specific residue coverage, integer transfers and the support bound for these witnesses. [The determinant comparison](signs.md#scope-and-checks) and [slope comparison](radius.md#floor-data-in-a-rectangle) have separate scope limits.

Search used the program and historical indexes, semantic paper matches for parametric Presburger arithmetic, academic titles and sampled references and citations. Local coverage included the November 10, 2026 CS snapshot with citing years from 2020 and abstracts from 2018, the July 2026 Crossref links and arXiv metadata through December 25. The historical index was stale. The local preprint and DOI lookups for the periodicity paper returned no usable citation edges, and the 1966 DOI lacked a match. Later papers, primary texts and the tiling comparison were also checked directly. Coverage of editions and forward citations is incomplete. Priority is open.

**Decision.** The named linear relaxation fails even with several layers of exact overlap counts. Simultaneous realization at unrestricted width remains open. The sign transfer and the count of canonical patches merit independent challenge, particularly the use of a larger graph at the very same radius. The recoding and these deductions remain candidates. No independent confirmation is claimed.

## Replay

From the repository root, with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
set -e
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-relax
node graph/github_math.cjs "$D"/*.md
for file in residues inventory levels
do
  python3 -B "$D/$file.py"
done
cd lean
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for file in Bundles Clock
do
  "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true --stdin < "../$D/$file.lean"
done
```

The linked notes give exact test counts. Python checks finite arithmetic, parser and transfer fixtures. Lean verifies the rounding, residue, polynomial and fill lemmas with only `propext` and `Quot.sound` in the axiom reports. The graph, period, determinant and pattern-count arguments remain informal.
