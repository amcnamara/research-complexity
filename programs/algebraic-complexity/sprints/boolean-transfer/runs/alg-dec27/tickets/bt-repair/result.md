# The cost of preserving an approximate product

**SHIFT · candidate hand proof.** For the ordinary Hamming matrix $M$ of a full Boolean predicate, let $B$ be a given nonnegative product of width $r$. Write $`E=M-\epsilon J-B`$ with $`0\lt\epsilon\le1`$, $`\lVert E\rVert_{\max}\le\delta`$ entrywise and ordinary real rank $p\ge1$. Appending a factorization of $`E+tJ`$ spends $t$ and leaves shift $\epsilon-t$. Width counts every nonnegative outer product, including constants.

**The worst-case spend is of order $`\delta\sqrt p`$** at any fixed polynomial budget between $2p$ and $`Cp^a`$. The constants may depend on the polynomial. This holds even if $r=O(N+p)$. A positive shift remains possible with a polynomial guarantee for all large $p$ precisely when $`\delta\sqrt p/\epsilon`$ stays bounded. The polynomial degree may depend on that bound.

| Question | Finding |
|---|---|
| How much suffices? | For arbitrary signed arrays use $4p$ terms at $`t=\delta\sqrt{2p}`$, or $2p$ at $`t=6\delta\sqrt p`$. Taking a fixed tensor power allows any fixed positive multiple of $\delta\sqrt p$ at polynomial width for large $p$. See [the cost table and proof](transfer.md#upper-bounds). |
| What forces this scale? | For each polynomial budget there is a [full dictator example](cutoff.md) on $`N=O_a(\log p)`$ bits with $`r\le2N-2+2p`$ and $`\delta=\Theta_a(\epsilon/\sqrt p)`$. Every $t\lt\epsilon$ fails the budget for either sign, including $t$ arbitrarily close to $\epsilon$. At $t=\epsilon$ just $2p$ terms suffice. |
| Does the error family depend on the budget? | The exact cutoff example does. A [single block diagonal sequence](transfer.md#a-single-sequence-against-every-polynomial-budget) defeats every polynomial at positive remaining shift, with $`\delta/\epsilon\to0`$. Its bit length can exceed $\log p$ by an arbitrarily slowly growing factor. Padding to $N=p$ gives $r=O(N)$. |
| Can both signs really arise? | The [placement argument](transfer.md#placing-either-sign-of-an-arbitrary-error) embeds both signs of any bounded array of rank $p$ and prices the extra bits. The supervisor suggested paying from the dictator's fixed bit. Reserving other oriented mismatches also handles $\epsilon=1$. |
| What changes for projections? | The same graph construction gives [an unconditional convex body](bodies.md) with exact best dilation $q/D$ of order $\sqrt p$ from $2p$ to $`Cp^a`$ inequalities, including extended formulations with unrestricted auxiliary dimension and translations. |

The lower bound is by counting. The predicate is explicit. The choice of hard error labeling is nonuniform. Both matrices $`M-\epsilon J`$ and $B$ are cheap in the example. The former costs at most $2N-1$ terms by itself. Hardness of **adding** factors leaves [the all-shifts Boolean question](../../../../../../STRATEGY.md) open. No conclusion about unrestricted refactorization, circuit hardness, or an algorithm constructing the hard labeling follows.

**Decision.** Keep the [previous error correction](https://github.com/amcnamara/research-complexity/blob/595d59281ed0831e7714c694a4cb50bc6e8874e6/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-shift/sensitivity.md#repairing-a-signed-error-with-positive-summands) at its proved accuracy. The Hamming premise alone cannot improve the square-root dependence. A further transfer needs information about the actual errors or permission to replace some of the supplied terms. A separate review could test the finite sign count and the matching upper construction, especially the strict endpoint and quantifiers over polynomial budgets.

## Sources, overlap and verification

* [Hrubeš, 2020, Theorem 2.3](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=6) concerns the minimum over positive shifts of the Hamming matrix. [Lemma 3.9](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=15) permits rank plus one terms at a sufficiently large positive rank-one addition. It gives no uniform small budget for the added offset.
* [Hrubeš, CCC 2024, Theorem 13, Lemma 14 and Appendix A](https://drops.dagstuhl.de/storage/00lipics/lipics-vol300-ccc2024/LIPIcs.CCC.2024.13/LIPIcs.CCC.2024.13.pdf#page=8) is the closest counting precedent. Its finite-set bound $`2^{O(w(p+w)^2\log m)}`$ for $m$ test points in dimension $p$ with $w$ inequalities already suffices for the asymptotic missed labeling. His proof uses quantifier elimination. The [direct proof](cutoff.md#a-counting-bound-with-no-positive-margin-assumption) counts signs of minors with explicit constants. It uses the established Warren–Alon bound in [Hrubeš and Talebanfard, v1, Theorem 10](https://arxiv.org/pdf/2105.11996v1#page=7). The polynomial graph family is due to [DeVore, Section 3, Theorem 3.1](https://doi.org/10.1016/j.jco.2007.04.002). Neither general trace counting nor this family of vectors is proposed as new.
* [Braun et al., v3, Theorem 5](https://arxiv.org/pdf/1204.0957v3#page=16) and [Braun and Pokutta, revision 5, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/) constrain completions of shifted unique disjointness at intersections of size zero or one. They do not provide the bounded low-rank residual on the other pairs needed here. [Pelleriti and Pokutta, v1, 21 December 2026, Corollary 3.6](https://arxiv.org/pdf/2612.35578v1#page=17) uses bounded independence for a normalized shifted Hamming matrix. For the unnormalized shift $\epsilon$ here their parameter would be $`\eta=\epsilon/N`$, and the dictator coordinate is fixed. No argument here depends on that preprint.
* The [selection comparison](transfer.md#upper-bounds) gives the rectangular maximum-volume and tensor precedents. The [geometric comparison](bodies.md#equality-and-comparison) records the scope of the earlier convex-body estimates. The proposed contributions are the exact correction boundary, its budget and input accounting, and the corresponding projection consequence. **Priority is open.**

The search started at `c6c8286124d4a2d7b510ab2066f72ffdb48c31eb`. It included the program and earlier local indexes, public lexical and semantic results, the offline academic graph, direct paper searches, citation checks and primary PDFs. The older local graph was flagged stale. Topics included constant additions to nonnegative factorizations, shifted unique disjointness, separation complexity, approximation by projected polytopes, unconditional bodies and column selection. The local citation data use the 10 November 2026 CS snapshot with citing years from 2020, July 2026 Crossref-to-arXiv links, and arXiv updates through 25 December. Searches included preprint and journal identifiers where available for Hrubeš–Talebanfard, Rothvoß, Mikhalev–Oseledets, Litvak et al., Rudelson and Averkov et al., plus the Hrubeš and DeVore publication identifiers. The citation search found no CS snapshot identifiers for Litvak et al. or for Barvinok's tensor selection paper. Wider OpenAlex citation requests were rate limited. This coverage cannot establish absence of earlier results.

## Replay

From the repository root with the pinned Lean 4.19.0 and adjacent Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-repair
python3 -B "$d/cutoff.py" || exit 1
python3 -B "$d/placement.py" || exit 1
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
for f in Cutoff Graphs Placement
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$f.lean") || exit 1
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[Cutoff replay](cutoff.py) checks all $4096$ input pairs for each of three shifts and both signs, plus overlap, padding, anchors and finite count parameters. [Placement replay](placement.py) checks coefficient payments, odd cardinalities, all pairs on three arbitrary-error placements and coordinate sign changes on small graphs. These exact computations test identities, without searching for the hard split.

[Cutoff](Cutoff.lean) verifies recovery and endpoint payment. [Graphs](Graphs.lean) checks the diagonal and overlap by the polynomial root bound, including signed support. [Placement](Placement.lean) checks the pair weights, cardinality, reserved rectangle and translated exclusion. The nine declarations use only `propext`, `Classical.choice` and `Quot.sound`. The sign count, linear elimination, selection, uniform asymptotics, lower-bound existence and entire transfer remain hand proofs pending independent review.
