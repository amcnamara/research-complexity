# Sharp affine rank for lists of arbitrary ordinary width

**PROOF · mass · candidate.** The previous rank order is optimal even with no limit on ordinary refinements. Let $S$ count switches of the first link and let $`K=\lceil\log_2 n\rceil`$. For every fixed linear budget $`A\le CS`$ on total absolute mass, one exact substituted signed list with $K$ available joint settings requires

```math
r=\Omega\!\left(\frac{S}{K(\log_2 K)^2}\right)
=\Omega\!\left(\frac{n}{(\log_2\log_2 n)^2}\right).
```

This permits arbitrarily many additional ordinary literals. The proof even permits a complete failure source from **any** link in each term. The [previous first-link construction](../bit-long-refinements/list.md) at `7ed41e7ad2a186c4881d25972f2838e57361580c` attains this order with $`A\le2112S`$ for large $n$. In particular the minimum rank has this order for every fixed $`C\ge2112`$. The lower bound uses the earlier candidate signed moment and folding estimates. Independent review remains open.

I wrote the previous interval construction, the bounded-width argument and the earlier helper and signed-law arguments. I knew the obstruction to deleting rare terms. I recorded this exposure and predicted before comparisons that the new order persists at arbitrary width. My first test concerned the largest band of changes. Its high powers are expensive after collection, but that test depends on the frozen values at incorrect register settings. A proof for arbitrary lists needs a different estimate.

## What changed

[The preceding width estimate (17)](../bit-long-refinements/width.md#a-matching-range) covered ordinary width $w$ from eight through $`\lfloor\log_2 K\rfloor`$. The [previous general estimate (15)](../bit-joint-helpers/settings.md#lower-estimate) at `8add699f30d268900e5fb960ce4c8911220ca79c` allowed every width but gave only $`\Omega(S/(K^2\log_2^3(K+1)))`$. For this budget the improvement is a factor of order $`K\log_2 K`$ in the width-independent lower estimate.

The new argument controls the geometry of **all the affine tests together** on the original lifted bits. Coordinate projections act on the test used to prove a lower bound. The underlying list, all register settings and all literal polarities remain in the calculation.

1. [Projection and loss (1)–(6)](projection.md) use one potential for two operations. Project away a coordinate whose tilted sign has low mean, or enlarge the current space if a coset has nearly maximal weight. Both operations decrease the potential, even when the dimension changes. The survivors have a gap for every nonmember and a stronger gap proportional to the size of every short set of field reversals.
2. [Two sparse cuts (7)–(11)](cuts.md) give the key saving. Across a cut the mixed change is bounded by the **product** of its two nearby counts plus a tail. Between two well-separated sparse cuts, one nearby count from each cut is bounded by the number of points strictly between them. The combined changes would be too small to pay the short-set gap unless the middle is large. Grouping cuts by their prefix counts now bounds the diameter of every minimal support. Only $`O(rt)`$ positions are lost at the scale $`t=\Theta(K\log_2 K)`$.
3. [One test for the product (12)–(18)](rank.md) applies this estimate to the earlier [nearest-word and exterior subtraction argument](../bit-joint-helpers/products.md#which-perturbations-can-change-the-test). A fixed register is evaluated on each full input. At least one frozen sum must equal one there. Multiply the residuals for every setting and price every product of terms. Even if all factors use the same sites, the number of distinct occupied sites controls both the surviving Fourier weight and every movement of a nearest word. For each exterior factor the signed subtraction must change some tested coordinate or the whole mixed difference cancels. Keep the signed moment and its cutoff at the full frequency before taking absolute values.
4. The [finite bound (14)](rank.md#model-and-finite-bound) says that rank at most $`2^{-90}W`$ forces mass at least $`W\,2^{t/(2K)}/(1024K)`$ for the $W$ disjoint choices there. Setting $`t=64K\lceil\log_2(K+1)\rceil`$ forces more than any fixed linear budget in that rank range. At $`n=2^{256}`$ we get $`W=2^{205}`$ and $`r\gt2^{115}`$ already at budget $`2112S`$.

The proof uses the [window construction (10)](../bit-even-violations/fold.md), [linear moment estimate (2)](../bit-even-violations/linear.md#one-law-for-linear-size-observations) and [activity parity lemma (7)](../bit-even-violations/activities.md) at `b769f6445c7f50a804bccb5646451211723359c2`. Their required conclusions are collected under [signed test data](rank.md#signed-test-data). In particular the activity parity is unrestricted, and every physical pair is lifted independently given the raw assignment. A complete failing pattern on the signed support forces a literal comparison mismatch even for count error two. The [earlier independent review](https://github.com/amcnamara/research-complexity/blob/5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seventeen/review.md) covers the unextended chain. It does not verify these later lemmas.

## Costs and adverse tests

The lower bound allows unlimited computation of the register and arbitrary subsets of its settings per term. It assumes no limit on the printed length or coefficient precision. [The matching upper bound](controls.md#cost-at-the-matching-order) uses an explicit acyclic circuit and a fixed rational list. There is no error or randomness. Gate values are required to be consistent. Integer-unit costs and proof terms on wrong definition rows are outside this result.

| Resource | Matching first-link witness |
|---|---|
| Available joint output | One word of $`\lfloor\log_2 K\rfloor`$ bits, using at most $K$ settings |
| Affine readings | Rank $`G-1`$ for $`G=\Theta(S/(K(\log_2 K)^2))`$ batches |
| Absolute coefficients | At most $`2112S`$ for the full list, both signs included |
| Binary definition gates and input incidences | $`O(S/\log_2 K)`$ each at depth $`O(\log n)`$ |
| Indexed print including rationals | $`S\,2^{O((\log_2 K)^2)}=S^{1+o(1)}`$ bits |

* [High powers (19)](controls.md#high-powers-in-the-top-band) cost at least $`2^s-1`$ per interior path for a positive frozen polynomial with $s$ roots in the top band. A physical assignment places the opposite extreme on that path. Evaluating the frozen polynomial there bounds the absolute coefficients **after** collection. This only tests the specified path and polynomial rule.
* [A sparse guard](controls.md#sparse-term-on-a-full-reading) of probability $`2^{-K^3-4}`$ can be added at the matching rank order. Removing it changes the full residual product from zero to one throughout a reachable reading. The lower bound keeps the term and charges the sites it uses.

## Reproducible checks

* [Potential.lean](Potential.lean) proves the pivot estimate from the projected mean bound, the two potential drops given the corresponding weight updates and the step budget. [Loss.lean](Loss.lean) proves the short-set estimate directly by a finite mean. With $`g_i=1-\sigma_i`$, the ratio is $`e^{-2\beta |S|}`$ times the mean of $`\exp(2\beta\sum_{i\in S}g_i)`$. Apply $`e^u\le1+2u`$ for $`0\le u\le1/4`$ and use the mean defect bound. The file also proves the dual sign triangle inequality.
* [Cuts.lean](Cuts.lean) proves separation (11) for actual finite prefix sets from the individual cut prices, density, coset gap, short loss and triangle hypotheses. It also proves that equal floor indices force a short middle. Lean 4.19.0 prints only `propext`, `Classical.choice` and `Quot.sound` for all eleven declarations. The interpretation on the changing spaces, analytic field and cut estimates, final interval cover, signed chain inputs and full product application remain hand arguments.
* [fields.py](fields.py) checks both priorities of the operations on all 374 binary subspaces of five coordinates at two rational values of $`e^{-\delta/8}`$. The fields are enlarged to make changes visible on small spaces. There are 765952 dual triangle tests and 494 short inversion profiles on four correlated blocks of 128 signs. It also checks the finite integer inequalities for $`n=2^K`$ with $`64\le K\le4096`$.
* [products.py](products.py) checks the top interval through 512 roots. At eight positions the positive two-root setting prints 21120 source and boundary products, with 3840 conflicts and 16000 nonzero terms after collection. Its mass goes from $`33792/35`$ to $`27648/35`$. The residual test includes 16 settings and a 4100-bit guard. Two tie orders give 64 mixed subtraction tests and 7800 nonzero mixed differences. One order has all final totals zero, the other has 24 nonzero totals. Deliberately shifting the signed moment along with the omitted mask breaks 13 of the 64 cancellation tests. These are controls of the signed expansion on small supports, independent of the asymptotic distance hypotheses.

Run at the repository root with the sibling math checkout.

```sh
set -eo pipefail
root="$PWD"
work="$root/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-wide-signed-lists"
python3 -B "$work/fields.py"
python3 -B "$work/products.py"
node graph/github_math.cjs "$work/"*.md
node --test graph/test_markdown_math.cjs
export PATH="$HOME/.elan/bin:$PATH"
cd "$root/../math"
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for file in Potential Loss Cuts
do
  lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/$file.lean"
done
```

## Comparison and priority

[Braulov, Filmus and Smal, v1, Definition 2.1](https://arxiv.org/pdf/2612.37676v1#page=5) give the pointwise weighted weakening convention. [Filmus et al., v2, Theorem 4.17 and Proposition 4.18](https://arxiv.org/pdf/2302.06241v2#page=25) give the parity proof and affine partition background for Tseitin. The resource here is the joint rank across one signed list and one deterministic output.

[Abdesselam, v2, equation (1) and duplication on pp. 4–5](https://arxiv.org/pdf/2207.07603v2#page=4) describes the coefficientwise correlation comparison technique. The finite binary comparison is proved directly in (4), following [the earlier argument](../bit-single-helper/correlation.md#comparison-for-arbitrary-signs) at `9059467c24fbe6e7ec10a0ae4a7d77586b06d515`. [Gurjar and Vishnoi, v3, Fact 3.1](https://arxiv.org/pdf/1807.05164v3#page=9) records binary circuit decomposition for symmetric differences of circuits. Here a support splits by successive removal. [Chandrasekaran, Chekuri and Zhu, v1, footnote 4](https://arxiv.org/pdf/2610.33918v1#page=7) discuss a gap and proposed repair for a regular matroid counting argument. We use no such counting bound. The specific steps here are the common potential for projection and enlargement, then the price of the inner sides of two sparse cuts.

I searched the program and local history indexes, semantic matches and public sources for joint signed mass, affine tests, support distances, hitting and correlation inequalities. I sampled references and citing papers under preprint and publication identifiers where available. Coverage included S2AG CS of 10 November 2026 with citing years from 2020, Crossref to arXiv of July 2026, arXiv metadata through 25 December and selected OpenAlex updates of 26 December. Local history reported staleness. The ITCS identifier, the December hitting preprint and the correlation preprint lacked resolved S2AG entries, and the regular matroid reference lists were incomplete. The locators use the stated preprint versions. Priority remains open.

## Scope and next decision

The [mass obligation](../../../../../../OBLIGATIONS.md) stays open. An arbitrary separator reads the entire explicit description, can reuse gates and merge same-colour answers, and may choose its output freely on mixed descriptions. The first unsupported step is deriving an exact identity of single-source terms on all lifted assignments from colour agreement alone. A conversion using (12) would also need linear absolute mass, the stated joint range and $`r=o(S/(K(\log_2 K)^2))`$. A threshold vote may vary in magnitude even on promised inputs. No necessary rank property of arbitrary separators follows here.

A review should first challenge (10)–(11) when most points lie in two tight clusters with few between them, and check that (17) preserves the full moment for repeated exterior factors. A distinct next question is whether the matching rank and linear mass can coexist with only $`S K^{O(1)}`$ printed terms. The present tuple expansion spends $`S\,2^{O((\log_2 K)^2)}`$ terms in its upper estimate.
