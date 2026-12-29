# When a deterministic list of paddings survives a rare error set

**BARRIER · uniform · candidate.** This is a statement about sets of synthetic printed products. With sufficiently few background rows determining a positive error, even one easy-to-print padding is always clean. With additional sparse restrictions we can still print a list with a strict clean majority for every core. Under the error budget alone one fixed family of error sets can eventually hit every list of every fixed uniform polynomial-time printer.

## What changed

Use exactly the [locality-three print measure](../bit-dense-control/density.md#measure) at `c0a9c8eb85f81d324927fd94c2f9cb32b14ff05e`. Each ordered choice of names counts separately, including irrelevant names. At dimension $m$ count errors as a fraction of **all** promised prints. Write $`h_2`$ for binary entropy and take the budget

```math
2^{-\gamma m-m^\epsilon},\qquad
0\lt\epsilon\lt1,\qquad
\gamma=\max_{0\le z\le1}\big[h_2(z)+\log_2(1+(1-z)^3)-1\big].
```

The [parent count](../bit-free-names/copies.md) at `88a47fda3ae5ff96bc0cbdfdeb6c65e1e5aced39` gives a clean background at each sufficiently large length. Its choice may depend on the errors. Here each padding appends $`k=m-n`$ coordinates whose only mutual edge is the zero loop. Every promised smaller print $X$ of dimension $n$ embeds by constants and copies of its raw bits. The common list is specified without seeing $X$ or the errors.

| Hypothesis on bad backgrounds at each fixed core | Guarantee |
|---|---|
| Every bad background can be certified by at most $s$ complete background output rows | Every padding by zero functions is clean simultaneously for all cores below the [row threshold](width.md#bounds). A single fixed one suffices. |
| Also allow $M$ exceptional terms specifying a single record in each of sufficiently many rows | A common list of $`2M+1`$ paddings has at most $M$ errors at every core. This length is necessary in general. |
| Each exceptional term instead allows up to $`\ell`$ records per selected row | A common list of $`4M\ell+1`$ has at most $`2M\ell`$ errors at every core under the [explicit width condition](majority.md#a-representation-that-can-be-checked-term-by-term). |
| Only the error fraction is bounded | One family can [hit all uniform lists](quantifiers.md) on every core, while almost all background choices avoid errors simultaneously at the smaller scale. |

For the three positive guarantees the sufficient leading condition is $`(6n+3s)\log_2 m\le(1-\delta)m^\epsilon`$ for any fixed $`0\lt\delta\lt1`$ at large lengths. In particular take $`n=s=\lfloor m^\epsilon/(12\log_2 m)\rfloor`$. At the opposite margin $`(6n+3s)\log_2 m\ge(1+\delta)m^\epsilon`$, even dependence on a fixed set of $s$ background rows can spoil any polynomial list at one core in the range $`n+s=O(m^\epsilon/\log m)`$. [The exact price](width.md#bounds) narrows the gap to $`O(\log m)`$ bits for any fixed polynomial list bound. Positive certificates are relative to valid loop backgrounds and may vary with the core and the error. Membership depending on at most $s$ rows is a sufficient special case.

The list consists of zero tables with ordered names indexed by polynomial evaluations. For the exact variant take $q$ the first prime above $2k$ and $D$ least positive with $`q^D\ge2M+1`$. An exceptional term must fix at least $D$ rows. For the general variant use $`q^D\ge4M\ell+1`$ instead and require at least $`\max(1,2\ell(D-1))`$ rows. For polynomial $M$ and $`1\le\ell\le m`$ the [printing cost](majority.md#uniform-resources) is polynomial, including $`\Theta(m\log m)`$ bits per copy. The majority may depend on the core. No procedure for recognizing clean members is assumed.

## Proof route and adverse cases

1. [Count the promised denominator](mass.md) within polynomial factors for each colour, even using just one-edge graphs for the lower bound. The new estimate controls the random predecessor bias after prescribing the first edge. It replaces the earlier $o(m)$ loss in the exponent by $`O(\log m)`$.
2. [Count completions of fixed zero rows](width.md#completions-with-asymmetric-fixed-rows) to polynomial accuracy even with different numbers of fixed successor and predecessor outputs. A certified error at a listed member would exhaust the budget. The reverse example records the same selected tuple of rows from each listed print and declares every match bad.
3. [Restrict the exceptional terms](majority.md#construction-and-count) using agreement of polynomial evaluations and the usual list recovery bound. [Adverse examples](majority.md#stress-tests-and-quantifiers) target single words, distribute errors among cores and catch all zero tables by ignoring the names.
4. [Reverse the order of choices](quantifiers.md) by charging the descriptions and output lengths of all printers at once. For the unrestricted counterexample the deletion has a quasipolynomial-time membership test on promised prints. The variant above the row threshold also catches all polynomial exponents with $`O(\log^2 m)`$ extra slack.

**Uniform canonical pairs.** [The full-description test](quantifiers.md#canonical-pairs-on-full-descriptions) composes with the published promise-pair map at `6f158618f822b5eee0fe0b7bef6b08cce7cdfdec` as a premise. Normalizing to one polynomial dimension in the entire input length gives a common printable mask under the short certificate bound. Even one additional singleton per core changes that conclusion. Three masks still give two clean products per input, but one error family on an injectively printed canonical image defeats every uniform polynomial-time choice of a single clean background, even one reading the whole pair. The test concerns this embedding and supplies no lower bound for the underlying pair.

**Scope and next decision.** The [uniform obligation](../../../../../../OBLIGATIONS.md) remains open. This gives no implication from running time to either structural hypothesis, and no lower bound on unrestricted separators. A short description alone is insufficient. For these masks the single test that every background truth table is zero already spoils every member. A distinct next question is whether one can allow terms that restrict truth tables while leaving all names free, by varying the actual functions in a uniformly printed family with a unique mutual loop. A first adverse test would prescribe the truth entries used to enforce that loop and count the total mass of that common event.

## Exposure, prediction and comparisons

I authored the parent background count and the earlier guard argument. Before comparisons I recorded that exposure and predicted that a bad zero padding certified on few rows would have enough completions, at logarithmic cost per row, to violate the budget. The rival was a cheap prescription with exceptionally few valid completions. I also recorded the polynomial-evaluation list test, the asymmetric completion prediction and the simultaneous description-count test before carrying out their respective constructions. After seeing the published agreement comparison I recorded the common-length normalization and singleton test before applying them to canonical pairs. The refined proof avoids paying for a second fixed output when just one row of a coordinate is read. These are author deductions and checks. There is no independent review credit.

At starting revision `304bd44260cd0b5b8b900774e2473831ab061e1c`, [the earlier explicit projection](../bit-free-names/padding.md) treats a specified deletion. [One-machine comparisons](../bit-one-machine/comparison.md) discuss length advice. [The generated-address construction](../bit-succinct-models/prefix.md) concerns exceptional inputs induced by a directed model. None supplies a uniform choice for an arbitrary set satisfying just the fraction budget.

* [Buhrman and de Wolf, Section 4.1](https://homepages.cwi.nl/~rdewolf/publ/other/tcs.pdf#page=6) give the usual certificate definition. Here agreements refer to complete printed records and completions must lie in the loop domain. The mass of such a restricted cylinder requires an additional proof.
* [Reed and Solomon, pp. 301–302](https://sites.math.rutgers.edu/~zeilberg/akherim/reed.pdf#page=3) use polynomial evaluation. [Lund and Potukuchi, Theorem 5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol176-approx-random2020/LIPIcs.APPROX-RANDOM.2020.30/LIPIcs.APPROX-RANDOM.2020.30.pdf#page=3), also [preprint v3, Theorem 2.3](https://arxiv.org/pdf/2005.02478v3#page=3), state the Johnson bound for list recovery. We use the zero-discrepancy case on selected rows. Neither the agreement estimate nor the general coding method is a novelty claim. A related [metadata hit](https://arxiv.org/abs/2404.00206) is withdrawn in version two and unused.
* [Moisset de Espanés, Osses and Rapaport, Section 2.1](https://arxiv.org/pdf/1203.1595v1#page=4) fix source nodes in a random Boolean network. [Marcus, Turner, Bunin and Derrida, v2, pp. 5–6, equation (8)](https://arxiv.org/pdf/2603.01008v2#page=6) reduce a second moment to a diagonal binomial sum in an ensemble allowing repeated input names. Here we condition on evaluations of two separate maps with distinct names inside each row. The second bias is random, and the two sets of unfixed output positions can be different. We require finite-dimensional upper estimates uniform in those sets and an injective conversion to promised prints.
* [Vitányi, p. 212](https://homepages.cwi.nl/~paulv/papers/sorting.pdf#page=4) uses the elementary bound on the number of short binary descriptions. The [preprint record](https://arxiv.org/abs/0905.4452) and [chapter](https://doi.org/10.1007/978-3-540-32777-6_9) were also checked in the offline graph. The chapter DOI did not resolve there. The broad offline sorting query exhausted its temporary storage limit after returning the preprint. I used the identifier and the primary text. Here we pay separately for the number of outputs, all syntactic cores and, in one variant, the cross product of two core choices.

* [Pudlák, Definition 8 and Lemma 5.5](https://arxiv.org/pdf/1601.01487v2#page=26) give the all-answers pair and transfer under a search reduction. I checked both directions of citations under the preprint and [published identifier](https://doi.org/10.1017/bsl.2017.32). The [agreement comparison](../bit-source-scope/agreement.md) supplies the program-specific premise. The singleton test separates a common list from an effective individual choice on the full printed inputs.

**Search coverage.** I used the scoped programs, local and paper indexes with lexical and semantic searches on planted loops, clean backgrounds, positive certificates and list recovery. The historical local graph reported staleness and program vectors varied in freshness during concurrent publication. The academic snapshot reports S2AG CS v2 of 2026-11-10, CS to CS edges from citing years since 2020, arXiv 316 with metadata updates through 2026-12-25 and Crossref to arXiv of 2026-07. I checked both citation directions under the linked preprint identifiers and available publication identifiers, including [the conference article](https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2020.30), [the evaluation code](https://doi.org/10.1137/0108018), [the survey](https://doi.org/10.1016/S0304-3975%2801%2900144-X) and the [2016](https://doi.org/10.1016/j.biosystems.2016.10.003) and [2026](https://doi.org/10.1088/1742-5468/ae727c) network articles. The conference and original code DOIs lacked resolved S2AG IDs locally. Some records had no returned edges. I used primary texts for the comparisons above and did not establish edition equivalence for the network papers. Search coverage is incomplete and priority remains open.

## Verification and replay

* [plant.py](plant.py) checks every nonzero first step in dimensions one through three by exact row laws, with a full pair check through two and a control dropping one prescribed predecessor value. Larger sums are numerical illustrations.
* [completion.py](completion.py) checks the asymmetric expectation against a sum over ordered pairs of words for all 340 row masks through dimension four. It counts maps with multiplicities through dimension two. Replacing one-sided pins by two-sided ones gives the wrong expectation.
* [lists.py](lists.py) verifies triple unranking, the printed names and widths, masks on synthetic constant cores and collisions. Across five examples it tries every subset of one more than the allowed hits for a single exceptional term, 299,075 subsets in total. It counts columns where the subset fits the palette. The largest exact case tests 123 words and 61 targeted errors. Separately, 992 variable tag strings check the canonical test’s prefix allocation, distinct unary zero records and the three-member adverse example. This checks the varying suffix and incidence counts only. These finite checks do not certify asymptotic thresholds.
* [Drift.lean](Drift.lean) and [Completion.lean](Completion.lean) check the two bias factorizations, uniform decreases and endpoint bounds. [Palette.lean](Palette.lean) proves the finite cap from agreement, including the ordered collision count. Lean 4.19.0 with trust zero reports only `propext`, `Classical.choice` and `Quot.sound` on the listed theorems. The conditional laws, concentration, asymptotic counts, guard injections, polynomial root bound, product, encoding and resource accounting remain hand arguments.

Run from the repository root with the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
D=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-uniform-padding
T="$PWD/$D"
for f in plant completion lists; do
  python3 -B "$D/$f.py"
done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for f in Drift Completion Palette; do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$T" "$T/$f.lean")
done
node graph/github_math.cjs "$D/"*.md
node --test graph/test_markdown_math.cjs
```
