# Omitted pairs · evidence and review boundary

[Surplus register](../../../../../../OBLIGATIONS.md) · [Construction](upper.md) · [Threshold](blocks.md) · [Polynomial exponent](lift.md) · [Separate prices](prices.md)

## Decision

Fix even $n$ and $`2n`$ rows, with the same matching of $b$ disjoint pairs of holes exempted from within-row violations in every row. The omitted fraction is $`b/\binom n2`$. Keep every empty row and same-hole collision and all other within-row pairs as sources. Require one identity on the whole Boolean board, with arbitrary further literals of either polarity and the sum of absolute real coefficients as cost.

**Candidate for independent review.** A perfect matching forces exponential mass. The threshold for a polynomial is exactly $`b=O(\sqrt{n\log n})`$. The construction and the two lower bounds give the following separate review targets.

| Result | Scope and dependency |
|---|---|
| [Equations (1)–(12)](blocks.md) give $`\log T=\Theta(\log n+b^2/n)`$. | Direct proof from the board definitions. The lower test allows at most two marks per row and one per hole. A matching and a star with $`n/2`$ missing edges give exponential and polynomial costs respectively. For bounded component size the matching number determines the log order. |
| [Equations (13)–(22)](lift.md) give $`\log T=\tfrac52\log n+4b^2/n+O(1+b^3/n^2)`$. | The lower test has no empty rows, with legal doubles in the selected pairs. All tested collisions are outside those pairs. The proof includes the moving endpoint calculation and invokes the normalized permanent inequality below. |
| [Equations (23)–(25)](prices.md) force both classes of charges separately. | At $`b=O(n^{2/3})`$ the same upper identity attains both prices within constants. The relative estimate on the empty-row price for $`b=o(n^{2/3})`$ uses only the elementary construction and the enlarged two-hole table. |

Each lower test is a single signed measure independent of the identity. For any given source label the estimates include **every** literal refinement, even when further literals witness another source. The two tests can separately constrain the same identity. For example, arbitrary payment to retained within-row sources cannot buy a smaller empty-row charge than (24).

## Structural checks

* Counting both marks of a legal double in the row surplus charges a missing source. A row with exactly its two paired marks has one active group and zero excess. Formula (3) counts active groups, then pays for the excess of *distinct active rows* inside a pair using actual same-hole collisions. The deletion in the first hole has zero effect where the second hole is marked too.
* Assigning four labels to every pair in a perfect matching needs $`2n`$ labels before row extension. Only $`2n-1`$ exist. Treating one pair as two singleton holes in (11) frees enough room for the injection. Paying for fixed singleton pins separately would give a factor two per pin. Joint averaging over unused labels removes this loss.
* Taking absolute values of all local entries before summing destroys calibration. At $`R=4`$ the absolute table sum is $`13`$ while the signed sum is one, already for unrestricted outside rows. In (19) summation comes first. The case of a forced label whose row accepts both individual marks needs the negative contribution of the double. The count factor in (18) changes at most one block in each summand.
* The upper identity has at most $`2^{O(n(b+1))}`$ unmerged terms on $`2n^2`$ bits, degree at most $`2n^2`$, rational coefficients of $`O(n(b+1)+n\log n)`$ bits and individual magnitudes bounded by the total in (1). The same bit order suffices after merging since the denominators have the common multiple in [the construction](upper.md). Enumerating all stated choices and integrating their degree-$`O(n)`$ polynomials by rational arithmetic takes $`2^{O(n(b+1))}`$ bit operations, including writing dense masks. No auxiliary variables, approximation or assumption on signs occurs. This is a coefficient bound, with no claim of a polynomial list, unary conversion, integer upper identity or search algorithm.

## Primary and local comparisons

* [Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), published 2 July 2024, Definitions 5–9 and 13, Proposition 12 and [§4 question 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=13) give the proof model and the surplus and functionality question. Their Theorem 2 also gives a plain exponential upper bound by retaining $`n+1`$ rows.
* [Tripodo, Hexagon 2611.01187v1](https://hexagonmath.org/pdf/2611.01187v1#page=1), posted 27 November 2026. Theorems 2 and 3 give plain exponential cost at bounded ratios and the plain log lower bound of order at least $`n^2/m+\log n`$. The matching model has many more sources than the plain model. A plain lower bound alone does not survive this change. Proposition 14, Lemma 15 and Corollary 16 give the functional comparison, including polynomial cost at ratio two using every within-row pair. Lemmas 8–11 supply the signed row deletion method and earlier calibrated blocks. We include the deletion calculation since the blocks here have different sizes and must respect retained sources. The [preprint page](https://hexagonmath.org/2611.01187v1) reports a formal companion, which has not been audited here.
* [Carlen, Lieb and Loss, Theorem 1.1](https://arxiv.org/pdf/math/0508096v1#page=1) bounds the absolute permanent divided by the factorial by the product of row root mean squares after transposition. This enters (22) on the nonnegative matrix after the signed local sums.
* [Mixed functionality](../ge-surplus-mixed/threshold.md) at `71549797299f82fcb1c4d8edacf20448b14f4d71` uses the four-label table when entire rows lack within-row sources. Here all rows have the same missing pairs. Deleting affected rows would discard the whole board. The construction uses a single common pool of row labels in (11) and a different reservation of slots in (18)–(19).
* [The prior subset estimate (15)](../ge-surplus-cube/sources.md) at `1f8e9beb7eb49563fc90a5f8b2ceae552a44a402`, pending review, would give only $`X=\Omega(bn)`$ from the omitted set. Indeed $`C=\Theta(n^{5/2})`$, the omitted subset has zero payment and its fraction is $`b/\binom n2`$, so the right scale after multiplying by $`\sqrt n`$ is $bn$. Even for a perfect matching this is smaller than the map lower bound of order $`n^{5/2}`$. The one-double test there and the plain exponential theorem above leave the present transition undecided. Neither is an input to (7) or (13).
* [The moving endpoint argument](../ge-surplus-transition/boundary.md) at `6c9d3e0b911e08837d0b3c859dd98504831aac74` supplies the starting polynomial and two-pin derivative. Its original map-only support is insensitive to the matching. Equations (14)–(22) mix variable map sizes with signed occupancies before bounding the columns.

The initial checkout was `3dc05cd091286451ba7e0bb104c61ca07a7a7112`. The program, semantic and academic searches covered total coefficient size, sparse or partial functionality, disjoint pairs and calibrated blocks. The local snapshots covered S2AG computer science on 10 November 2026, Crossref links in July 2026 and arXiv metadata through 25 December. Both citation directions for [arXiv 2205.03577](https://arxiv.org/abs/2205.03577) yielded 27 indexed references and a citing record on unary Sherali–Adams. The ICALP DOI was indexed by title but lacked a resolved S2AG citation key. Current web searches and primary statements supplement this incomplete coverage. Recent preprints, other editions and unindexed citations may be missing. Literature priority and independent verification remain open.

## Reproduction

From the checkout root with Python 3, the Lean 4.19.0 pin and built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the local math checkout, run the following commands.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-pairs
for f in upper blocks lift prices
do
  python3 -B "$d/$f.py" || break
done
(
  cd lean || exit 1
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for f in Pairs Row
  do
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [Upper check](upper.py) verified (4)–(5) on all ordered pairs of masks with two, four, six and eight rows at $`v=0,1/3,1`$. Both sides have degree at most two in $v$. Of the $`65536`$ eight-row cases, $`65259`$ were over capacity. It checked exact integration for $`35`$ row multisets per matching size at $`n=2`$ and $`490314`$ at $`n=4`$, covering $`256`$ and $`4294967296`$ labeled boards by multiplicity. This part checks the symmetric polynomial and the grouping count. Row-order-dependent repairs were checked separately.
* [Deletion check](blocks.py) verified every nonempty test rectangle through $`R=8`$ starting at four, all singleton restrictions for $`h=2,3`$, extension weight by weight through $`n=4`$ and sample interpolation through group size twelve. The masses in (11) for $`n=4`$ were $`163/35`$ without omitted pairs and $`641/105`$ with either one or two.
* [Lift check](lift.py) enumerated all eleven possible local traces at interpolation vertices up to slot permutation, including the case of zero fallback with all three local marks allowed. For $`R=8`$ this gave $`43758`$ classes. It compared direct placement and expanded integral evaluations with the reserved-slot formula using exact fractions. For $`(n,b)=(2,0),(4,0),(4,1),(6,2)`$ there were respectively $`25,25,29,18`$ targeted or seeded collision tests and $`20,16,21,10`$ nonzero masses. The last two boards test finite algebra outside the asymptotic density assumption of (21). For $`(6,2)`$ the independently expanded total mass was $`23451171875/7440174`$. These samples do not enumerate the whole collision family.
* [Price check](prices.py) expanded (24) in both variables for $`55`$ small cases. For $`n=64,256,1024`$ with $`b=\sqrt n/2`$ the lower-to-upper ratios were approximately $`0.898,0.927,0.953`$. The upper bound divided by (25)'s main term gave $`0.550,0.658,0.768`$. Convergence can be slow. Only the proofs give the uniform estimates.
* [Product derivative](Pairs.lean) proves `step`, `differentiate` and `identity`. The integral lemma assumes the indicated differentiability, continuity of the combined integrand and unit endpoint values. Here those premises follow from the explicit polynomials. [Row norm](Row.lean) proves `row_square` under the scalar bounds in (21). All four `#print axioms` reports listed only `propext`, `Classical.choice` and `Quot.sound`. The translation to source columns, signed measures, calibration, placement identity, permanent input and asymptotics remain hand arguments.

## Review decision

First challenge (1)–(12) without using any surplus candidate as an oracle. Check the masks in the two deletion passes against boards with doubly occupied rows, then try to break calibration with positive pins across pairs and singletons. For (13) separately test the replacement of occupied slots, the nonconstant multiplier in (18) and the forced-label interpolation. For (25) only (1)–(12) and the variable-label table are needed.

A distinct successor question is whether a graph of omitted pairs common to all rows with matching number $`O(\sqrt{n\log n})`$ always has polynomial mass. A maximal matching gives a vertex cover of size at most twice its size. The conditioning argument at the end of [the threshold proof](blocks.md) can then cost $`n^{O(b+1)}`$ for matching number $b$, which leaves the growing case open. A family with small matching number, large connected components and a superpolynomial lower bound would refute this extension. No assertion here determines the exact rate at linear matching size or the plain threshold at unbounded row ratios.

The construction is pinned at `71b36ddc99efe493bc758764092bc01c4bacb9c1`, the matching threshold at `7345501fc485edcd30055950be28169a6c21ca6c` and the sharper collision comparison at `15c113705a11a91844d4c9a71732816dbcb57bb6`. Use the result revision for the full evidence set including separate prices.
