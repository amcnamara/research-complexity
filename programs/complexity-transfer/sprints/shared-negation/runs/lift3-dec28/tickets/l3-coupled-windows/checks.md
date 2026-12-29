# Signed projections, replay and scope

The [cut argument and parity construction](coupled.md) are new hand arguments here, pending review. They use neither the induced packing nor the two lifting and degree assumptions in the lower comparison of the [brief](../../../../SPRINT.md). They do not decide that comparison.

## What the rank reduction would still buy

The [Lift2 basis reduction, (1)](https://github.com/amcnamara/research-complexity/blob/b4a855b667c831804812cc37fd76022e6a57308a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-windows/bases.md#exact-claims) and its [independent review](https://github.com/amcnamara/research-complexity/blob/b3c8fa95c74fdef8fd069aaaa712569ae5ebe260/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-bases/review.md) concern a single output. With $`m=2n`$ and $`M=2m(2m-1)`$, $`B(n,g)`$ compares all bases of one prescribed sparse $`2M`$-column matrix against weight $`M+g`$, rank $`M-1`$ sets missing its first-root unit. Write $`H(n,g+1)`$ for worst binary span membership on at most $`g+1`$ consecutive weights. The reviewed estimates are

```math
B(n,g)\le H(2M,g+1),\qquad
H(n,g+1)\le 2^g(n+1)^c(B(n,g)+1)
```

for a fixed $c$ and $`1\le g\lt n`$. The second direction uses several projections including tests on incomparable column sets. It does not impose an exterior-equation interface.

For example, suppose $`B(P,g)\le P^b`$ at every sufficiently large order at the proposed gap. Use the port column with its vertex charge in a distinguished row and one unit for each addressed edge value. Test the distinguished unit. A coherent choice sums to that unit, while the common tables with distinguished coordinate one annihilate every enabled column of a negative. On the promise use one monotone test per weight interval and the binary selector of [the earlier proof](../l3-window/proof.md#price-including-selection). The cost is at most

```math
O\left(P^2+\left\lceil\frac{P+1}{g+1}\right\rceil 2^g(P+1)^c(P^b+1)\right)
```

including all comparison producers, with $`\lceil\log_2\lceil(P+1)/(g+1)\rceil\rceil`$ NOTs. Thus $`2^g=O(\log P)`$ would still permit a growing saving at any fixed degree above $`1+c+b`$. The estimate does not transfer a literal eighth-power bound without size slack. The incidence lower bound does not supply a lower bound on $B$ or $H$. In the converse size comparison mind the quadratic increase from $n$ to $`2M`$ and the actual integer gap in the first inequality.

The [previous raw-wire reduction](../l3-window/limit.md#what-raw-inputs-change) replaces a slot by a strict threshold using lower positives and **simultaneous permissible substitutions** on both sides, trimming intervals. The current proof forces high answers on selected negatives, with no such general replacement rule. In particular a protected false answer at a different negative cannot just be inferred here. The parity-coordinate construction is itself a reason to record the representation. Discarding redundant equations alone does not recover a counting theorem independent of representation.

## Finite and formal checks

Run from the checkout root with Python 3, Lean 4.19.0 and the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-coupled-windows
python3 -B "$d/rails.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Coupled.lean")
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

[Coupled.lean](Coupled.lean) verifies a single pin change, signed forcing on an upper word, a decreasing terminal at common equality, mask containment, the sum of binomial coefficients and narrowing by a necessary condition. The pin, forcing and narrowing results print no axioms. The other three print `propext`, `Classical.choice` and `Quot.sound`. Host geometry, rank realization, elimination, the interpretation of the hypotheses, asymptotics and price are hand arguments.

[rails.py](rails.py) tested every nonempty proper cut and every positive loss on two controls. It used one batch and every distinct order of singleton drops, both forward and reduced. The four-cycle gave 14 cuts, 28 cut-loss pairs and 248 trials. The complete graph of order five gave 30, 225 and 4,650. Each trial checks two matched subwords, the resulting pins and the active witness on the mixed rows. The smaller graphs are controls for the identities.

A separate gate replay on a triangle uses exterior vertices zero and one of rank one each. The active vertex has even parity. The exterior parities are even except for a possible odd bit at vertex zero, called $q$. The negative has $`q=1`$ and the positive $`q=0`$. The rows use the [checked conditional insertion](../l3-review-windows/review.md) on both signs with both inputs to a missing choice gated off. In the table each integer mask uses the low bit for the false wire and the next bit for the true wire. The local flags mean inclusion of a unary zero equation and inclusion of the odd parity equation at vertex zero.

| Exterior index $h$ | Unary | Odd when $`q=0,1`$ | First projected row when $`q=0`$ | First projected row when $`q=1`$ | Decisions in that order |
|---|---:|---|---|---|---|
| 3 | 0 | 0, 0 | 0, 0, 0 | 0, 0, 0 | 0, 0 |
| 2 | 1 | 1, 2 | 2, 2, 1 | 2, 2, 2 | 1, 0 |
| 1 | 3 | 1, 2 | 3, 3, 3 | 3, 3, 3 | 1, 1 |
| 0 | 3 | 1, 2 | 3, 3, 3 | 3, 3, 3 | 1, 1 |

The local parity sign survives the first surplus intact. Its consequence in projected coordinates does not. Two further projected rows encode zero rows at the match and have the same uniform masks as the first row off it. Exhausting the triangle's 4,096 port words found 2,397 coherent words, all passing the parity test, and 108 live words with fixed local parities of odd sum, all rejected. Of the latter, 52 passed every edge test. The check also compares exterior parity with every actual exterior extension.

## Prior evidence

* The [matched construction](https://github.com/amcnamara/research-complexity/blob/40cdfd0e51d172679391ac8538b1ddabe8a2018e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-window/proof.md) and [independent review](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) supply the upper guarantees and the signed update. The old counting argument is separate. [Kardeş v1, Lemma 5.1 and Theorem 5.2, page 10](https://arxiv.org/pdf/2612.00464v1#page=10) already supplies a polynomial allowed to depend on a fixed saving.
* [Ikenmeyer et al., v2, Theorem 1.3 and proof on page 12](https://arxiv.org/pdf/1711.01904v2#page=12) identify monotone and hazard-free complexity on monotone functions. [Jukna v1, Theorem 1 on page 6](https://arxiv.org/pdf/2012.10976v1#page=6) treats removing negative literals in the absence of zero hazards. Here the producer may have arbitrary hazards. The two witnesses are exact Boolean words on a specified exterior rank. We force actual signed input values to a monotone decision on a larger word. They need not describe a single affine system. No three-valued correctness is assumed.
* Searched the shared program and cumulative semantic index for windows, projected signs, dual rails, hazards and monotone residuals, and the offline graph for hazard-free circuits. Semantic results included the earlier masked lift and Hall hazard work. Local history and DOI vectors carried stale-index warnings. Checked both citation directions for arXiv 1711.01904, 2012.10976 and 2612.00464, journal identifiers [10.1145/3320123](https://doi.org/10.1145/3320123) and [10.1137/20M1355240](https://doi.org/10.1137/20M1355240) and the [conference identifier](https://doi.org/10.1145/3188745.3188912). Consulted the preprint texts for the statements. No line-by-line edition comparison. The local snapshot uses S2AG CS v2 dated 10 November 2026, CS citing years from 2020, abstracts from 2018, Crossref to arXiv July 2026 and arXiv changes through 25 December 2026, plus selected updates. The journal and conference coverage differs, with missing older references. Kardeş had no resolved S2AG ID and only partial OpenAlex coverage. Priority remains open.
