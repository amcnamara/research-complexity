# One setting can normalize an interval of changes

**PROOF · mass · candidate counterexample.** The proposed lower bound fails. With $S$ switches on the first link and $`K=\lceil\log_2 n\rceil`$ available joint settings, one exact substituted list achieves

```math
A\le 2112S,\qquad
r=\Theta\!\left(\frac{S}{K(\log_2 K)^2}\right)
=\Theta\!\left(\frac{n}{(\log_2\log_2 n)^2}\right).
```

Here $A$ counts the absolute coefficients of the entire signed list and $r$ is the joint binary rank of all affine readings. This saves a factor of order $`\log_2 K`$ over the [bounded-width guarantee](../bit-even-normalization/rank.md#a-more-general-lower-bound) at `68260df5f2f68456fec3daeecadb83551980562f`. Only $`O(\log_2 K)`$ ordinary bits per term are needed. No signed-law estimate is needed for this counterexample. All asymptotic statements concern sufficiently large $n$.

I wrote the preceding bounded-width and whole-change arguments, including the question of long refinements, and the earlier helper and signed-law arguments. I recorded this exposure before comparisons. I expected the rank bound to persist. My first proposed test was to use random private lifts to remove wide terms while retaining the whole product of residuals at one reading. Two findings changed my prediction. A rare term can be indispensable after fixing the readings, and there is a direct construction using the extra ordinary factors.

## What changes after freezing the register

Suppose two possible positive changes at the same reading and setting are 9 and 11. A scalar depending only on these controls cannot send both to one. The following expression does so by multiplying one source factor $D$ by a function of the ordinary inputs.

```math
1-(1-D/9)(1-D/11)=D(20-D)/99 .
```

This pair occurs in the finite replay below. The construction extends it to many changes at once without paying separately for each interval index.

1. [Equations (1)–(4)](intervals.md#coding-intervals) pack signed intervals of odd changes into one word of $`k=\lfloor\log_2 K\rfloor`$ bits. Use short intervals at small magnitudes, where extra factors would be expensive. A prefix selects the band and the low bits select an interval. Only this one word is exposed in addition to the affine readings.
2. [Equations (5)–(8)](intervals.md#polynomial-for-one-interval) give a polynomial equal to one on the whole interval and zero at zero. The coefficients at a fixed degree, up to a common sign, are nonnegative combinations of tests that selected low bits are zero. Their sum over all tests equals the value at index zero. This pays for the simultaneous use of many intervals, including every inactive term.
3. [Equations (9)–(13)](list.md) select one odd batch using left-child parities. The batching uses the same direction order as [the earlier layout](../bit-affine-budget/batches.md#group-consecutive-levels-of-switches) at `445f5772c4eb338687d2c400dfc0ed4645c09be7`. Here a slab can be longer than the earlier choice. It only needs $`\ell\le m`$ and has $`b=2^\ell=\Theta(K\log_2 K)`$ positions per batch. Print the first factor of the integer change as a sum of complete first-link failure patterns, including both signs and changes of two. Supply the remaining powers by ordered tuples of ordinary lifted boundary tests. The same bits are reused everywhere, with both XOR preimages of one included. After consistent evaluation the sum is one on **every** assignment, regardless of every other link.

[The full charges (14)–(16)](list.md#pay-for-the-entire-list) count definitions and uses separately. There are $M$ positions in each physical row.

| Resource | Cost for one common witness |
|---|---|
| Joint settings | At most $`2^k\le K`$, with all internal counts hidden |
| Affine rank | Exactly $`G-1`$ for $G$ batches in (10) |
| Absolute mass before collection | At most $`2048S+64M\le2112S`$ |
| Binary definition gates and gate-input incidences | $`O(S/\log_2 K)`$ each, depth $`O(\log n)`$ |
| Printed terms and indexed bits including rationals | At most $`S\,2^{O((\log_2 K)^2)}=S^{1+o(1)}`$ each |

The [earlier single-source argument (4)](../bit-extensions/projection.md#a-lower-bound-even-with-unlimited-definitions) at `ca156a237ba4cadb85c7305259f6a6fc20a5845d` explains why linear mass is the right scale in this model. We allow real weights and give exact rationals. Evaluation is deterministic and exact. No claim is made about integer-unit cost, wrong gate rows or preserving the earlier number of terms.

## Which lower estimates survive?

* [Equation (17)](width.md#a-matching-range) gives matching rank order $`\Theta(S/(wK\log_2 K))`$ for every integer $`8\le w\le k`$ at the stated linear budget, counting all original bits fixed per term in $w$. The upper bound changes the interval lengths. The lower estimate substitutes variable $w$ into the finite [preceding contradiction (12)](../bit-even-normalization/rank.md#bound-the-dimension-seen-at-one-window). It inherits the [signed activity estimate](../bit-even-violations/activities.md) at `b769f6445c7f50a804bccb5646451211723359c2`, an internal candidate premise. That proof also rules out a saving for any fixed width under polynomial mass. The [scalar normalization rule (8)](../bit-even-normalization/rank.md#why-this-covers-the-requested-choices) still requires a constant multiplier after the controls are fixed.
* For arbitrary width the [previous estimate (15)](../bit-joint-helpers/settings.md#lower-estimate) at `8add699f30d268900e5fb960ce4c8911220ca79c` still gives $`\Omega(S/(K^2\log_2^3(K+1)))`$ at linear mass even allowing sources on any link. The sharp unrestricted-width rank remains open.
* [Equation (18)](width.md#all-settings-on-the-same-reading) evaluates the product of **all** frozen residuals on one reading that admits every legal odd change. Its degree is $b$ as a univariate polynomial. [Equation (19)](width.md#a-sparse-long-refinement-can-be-indispensable-on-a-whole-fiber) shows separately that deleting just one ordinary conjunction of uniform probability $`2^{-p-4}`$ can change that product from zero to one on an entire reachable fiber. This rules out deletion justified solely by marginal rarity. The rank improvement uses no deletion.

## Verification and scope

* [Masks.lean](Masks.lean) proves (6) by finite differences, independently of the permutation derivation. At a bit of weight $h$ and a current positive denominator $x$, the difference between the two reciprocal values is $`h/(x(x+h))`$. Charge the smaller value everywhere and the difference on the zero bit. Products of tests take unions. The theorem `elementary` proves nonnegative simultaneous coefficients and the exact sum of their masses for every degree.
* [Intervals.lean](Intervals.lean) proves the subset expansion with one factor separated, the value at any designated root, and the product bound for the all-degree charge under the reciprocal bounds. Lean 4.19.0 lists only `propext`, `Classical.choice` and `Quot.sound` for all seven printed declarations. The indexing, layout, instantiation by lifted sources, asymptotic bounds, residual controls and rank arguments remain hand proofs.
* [replay.py](replay.py) checks 16193 parameter choices from the formulas for $`32\le k\le4096`$ by integer inequalities. At $`b=16,32,256,512`$ it also checks mask inversion over the common denominator $`b!`$, disjoint code prefixes, total charge and (18) on every integer from $`-b`$ to $b$, including even values. These finite schedules use manually chosen interval sizes to exercise higher degrees at small sizes. The first trial at $`b=256`$ needed 72 words in 64. Increasing the third band's length from two to four makes it fit, at high mass. These stress tests do not establish (8).
* [physical.py](physical.py) reuses the [binary gates and exhaustive local tables](../bit-logarithmic-helpers/replay.py) at `f1042abec81a545675a1af3423c3d1340807ba59`. It checks all 544 odd boundary weight pairs at $`b=32`$, with explicit active ordered tuples on 64 pairs and repeated targets on 272 pairs. The circuit drops the low and overflow magnitude bits at the leaves since only odd leaves can win. The full counts use exact multiplicities before deleting contradictions. At $`n=32769`$, the 14-word test costs 53565030439 gates, 6716900746375909984 terms and $`\lceil A/S\rceil=11711`$. At $`n=2^{255}+1`$, the 256-word test at $`b=512`$ gives $`\lceil A/S\rceil=1601`$, including both signs, with 71 gates for the final encoding.
* [fiber.py](fiber.py) realizes all 32 signed odd totals on one vector of 67125247 affine readings at $`n=32769`$. A single wire carries the first-copy parity. A neighboring batch repeats an even set of outgoing ones, making every next-slab parity even. Only the nonzero boundary sites and the selected tree branch need evaluation. For every total it also tests the guard modification (19) on this width-14 variant with a 4100-bit conjunction and its one-bit neighbor, using all 16 words.

Run from the repository root with the sibling math checkout.

```sh
set -eo pipefail
root="$PWD"
work="$root/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-long-refinements"
python3 -B "$work/replay.py"
python3 -B "$work/physical.py"
python3 -B "$work/fiber.py"
node graph/github_math.cjs "$work/"*.md
node --test graph/test_markdown_math.cjs
export PATH="$HOME/.elan/bin:$PATH"
cd "$root/../math"
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for file in Masks Intervals
do
  lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/$file.lean"
done
```

## Prior work and remaining decisions

[Braulov, Filmus and Smal, v1, Definition 2.1](https://arxiv.org/pdf/2612.37676v1#page=5) give the exact weighted weakening convention. [Filmus et al., v2, Theorem 4.17 and Proposition 4.18](https://arxiv.org/pdf/2302.06241v2#page=25) give the Tseitin parity-tree and affine hitting background. [Broder et al., JCSS 2000, equation (4)](https://www.eecs.harvard.edu/~michaelm/postscripts/jcss2000.pdf#page=3) give the minimum-element symmetry used in the token proof. [Venkitesh, v2, Theorem 1.5](https://arxiv.org/pdf/2107.10385v2#page=4) characterizes hyperplane and polynomial cover costs for symmetric cube sets. Here all chosen roots must work with one charged set of original failure patterns and literal refinements. The [earlier singleton expansion](../bit-logarithmic-helpers/normalize.md#one-shared-output-and-one-reciprocal-expansion) pays for one reciprocal per possible value by sharing tests. The change here is to share **each elementary symmetric sum** and trade interval width against the cost of boundary powers.

I searched the program and local history indexes, semantic matches and public papers on weighted hitting, affine partitions, symmetric layer covers, polynomial interpolation and reciprocal tests. I sampled references and citations under available preprint and publication identifiers. Coverage included S2AG CS of 10 November 2026 with citing years from 2020, Crossref to arXiv of July 2026, arXiv metadata through 25 December and selected OpenAlex updates of 26 December. Local history reported staleness. The [ITCS publication](https://doi.org/10.4230/LIPIcs.ITCS.2024.48) and December preprint identifiers had unresolved S2AG coverage. The [journal version of the symmetric cover result](https://doi.org/10.37236/10600) and its preprint had separate records. Some citation lists were incomplete. The theorem locators above use the indicated preprint versions. Priority remains open. The [earlier independent review](https://github.com/amcnamara/research-complexity/blob/5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seventeen/review.md) covers the unextended chain. This result awaits independent review.

The [mass obligation](../../../../../../OBLIGATIONS.md) remains open. An arbitrary separator reads the full explicit description, can share gates or merge same-colour answers and is free on mixed inputs. No implication forces even an exact sum of single-source terms on all lifted assignments. A conversion would also have to control the coefficients, joint settings and rank. The counterexample supplies no necessary property of general separators.

The first review target is the joint charge in (6), (7) and (12) when masks and ordinary literals overlap across terms. A distinct next decision is whether width much larger than $`\log_2 K`$ can improve the new rank at linear mass on first-link sources. The existing degree estimate loses the extra width, while (8) stops paying for high powers in the largest band.
