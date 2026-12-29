# Allowing even count violations preserves both polynomial-mass rank thresholds

**PROOF · mass · candidate.** The answer is **yes** on the reviewed switched count chain. At polynomial real absolute mass, allowing a single arbitrary original clause violation, including a switch failure by two, gives the following minimum orders.

| Resource | Required and sufficient rank |
|---|---|
| Common affine readings on original terms after consistent evaluation | $`\Theta(n/\log\log n)`$ |
| All readings, including charged gate rows, at bounded arity | $`\Theta(n\log n/\log\log n)`$ |

The first row applies under substitution and also with a charged proof whose error terms have unrestricted readings. The second requires every helper read on either kind of term to be affine on consistent evaluation. A charged proof pays for full wrong gate rows and sums to one on the entire augmented cube. The mass lower bounds already apply to the coefficients on original terms alone. Both allow arbitrary literal refinements of either polarity, free reuse, any finite support and arbitrary real precision.

[The finite bound and its proof](threshold.md) give the quantifiers and a rank tradeoff. The [matching upper list](../bit-affine-budget/batches.md) at `445f5772c4eb338687d2c400dfc0ed4645c09be7` uses only odd discrepancies, one helper per original term and $`O(n\log n/\log\log n)`$ binary XOR definitions and input incidences at logarithmic depth. Thus at polynomial mass one can also **replace** an unrestricted violation proof by an odd-discrepancy proof with at most a constant factor in rank, with constants allowed to depend on the polynomial budget. Produce the fixed upper list for the same instance. This allows a redesign of the shared space. It supplies neither a term-by-term conversion nor containment in the given space.

## Why a count error of two no longer defeats the test

The [previous cut functional](../bit-affine-budget/odd.md#a-failed-extension-to-all-clauses) gives $`1/128`$ to a lifted switch pattern taking two zeros to two ones. Its parity equation is satisfied. The new test uses actual routed values on a smaller chain, where every switch really preserves its count. Here is the argument in four steps.

1. [Linear-size moment control](linear.md) improves the general lower bound from $`\Omega(\sqrt n/\log n)`$ to $`\Omega(n/\log n)`$. Isolate the first permutation so that interpolation is possible on both sides of the desired count. Reflect the falling-factorial denominator around that count, then interpolate on symmetric odd multiples. The product of losses stays bounded even with linearly many observed sites per link.
2. [Free activity signs](activities.md) allow a parity to read any number of activity bits. Truncate the activity moments. Low weights preserve the signed Cauchy estimate, high weights vanish and the transition range pays for expanding its neighboring links by exponential sign decay.
3. [Fold a smaller chain](fold.md) into sparsely observed rows. At a turn, two complementary wire values have the same sum as a constant zero and one. Alternating forward and complemented reverse passes gives 512 logical networks within one short run of physical rows. Outside a chosen window the wires need only constants and activities. A failed pattern at the exit, even a double failure, fixes one specific logical comparison error.
4. [One signed test for the entire shared space](threshold.md#one-functional-for-all-terms) first identifies the span of short combinations on the **original** coordinates. If the rank is too small, each necessary link has a window with few sites from its support. Choose the windows once, then take the smaller signed law, substitute and independently lift, and retain Fourier moments close to the short span in the original coordinates. The remaining character weight of a wide cube decays by a factor two per touched pair. One very influential site or a helper spanning many windows is allowed.

The charged strengthening uses [the local gate realization lemma](../bit-affine-budget/charges.md) at `dd572bdce07315beb6c7348fbb1bd0ec35ca42d5`. It converts the joint rank on all terms into an actual support bound. We use that support directly in the window count.

## Adverse tests and verification

I wrote [the earlier extension analysis](../bit-extensions/result.md) and [the batch and cut arguments](../bit-affine-budget/result.md). I recorded that exposure and predicted that the near-linear rank obstruction would survive, initially via improved moment control. That step alone loses a logarithm. The first attempt to vary the old initial layer above its fixed capacity failed. The first-permutation split, the activity cutoff and the smaller-chain substitution were developed during this investigation. The independently [reviewed no-extension theorem](https://github.com/amcnamara/research-complexity/blob/5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seventeen/review.md) covers the original chain. Its independent verdict does not cover the new estimates, the folding or the preceding candidate upper proof.

* [audit.py](audit.py) computes the interpolation weights exactly. At displacement one half their absolute sum is about 1.02385 for 1009 nodes at $`D=63`$. It checks the reflected product at every tested node and reconstructs a polynomial at the top cleared degree for $`D=1,2,4,8`$. On the pinned eight-wire network it checks all 40320 choices of the first permutation. Every one of the 56 possible output words occurs 720 times, but an internal sign has different conditional means. Thus the first observation factor cannot be treated as independent of that word.
* Two adjacent switches at a copy boundary share both intermediate wires. The forbidden triples of counts $`(0,2,0)`$ and $`(2,0,2)`$ have zero net error. With a common parity of three other batches, cutting off around zero alone gives $`-3/7168`$ on each single signed test and $`3/57344`$ on each joint test. Cutting off near the shared span gives zero on all six, including both helper polarities by linearity. At a smaller cutoff of four the peak price over the six-site patterns and the two tested characters is $`75/14336`$. This local experiment uses real permutations and uniform lifts. It tests the cutoff mechanism separately from the full signed law.
* [activity.py](activity.py) expands real-slice sign moments directly and checks the recurrence. It tests 5835 low, 1206 transition and 18744 high support intersections, plus 4096 scale and rounding cases. [fold.py](fold.py) fills a complete window with signed site names and compares every switch with the pinned generator. All logical switches occur exactly once. It also constructs the exterior permutations on 32768 and 65536 positions. These small logical dimensions check wiring, outside the analytic size hypotheses.

| Logical positions | Physical index bits | First active direction | Straight switches | Turns | Forward data switches | Reverse data switches | Compatible failed exit rows checked |
|---|---|---|---|---|---|---|---|
| 8 | 15 | 0 | 96256 | 8192 | 6144 | 4096 | 64 |
| 8 | 15 | 1 | 96256 | 8192 | 6144 | 4096 | 80 |
| 16 | 16 | 0 | 200704 | 16384 | 16384 | 12288 | 128 |

[Reflect.lean](Reflect.lean) proves the product reflection, central binomial estimate in product form and norm recovery from the weighted interpolation identity. [Activity.lean](Activity.lean) proves the one-step estimate from the sign recurrence, the two-step decay and selection of a lightly marked window from disjointness. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for the six declarations. The routing analysis, interpolation identity and grid calculation, harmonic and Fourier estimates, graph substitution and application to the proof calculus remain hand proofs.

## Reproduction

Run from the repository root with the sibling math checkout. The wiring tests check the bytes of `slice.py` at `ab31d097a0f201e4a3538f630ba4c8fdc12df86e`.

```sh
set -eo pipefail
root="$PWD"
work="$root/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-even-violations"
for script in audit activity fold
do
  python3 -B "$work/$script.py"
done
node graph/github_math.cjs "$work/"*.md
node --test graph/test_markdown_math.cjs
export PATH="$HOME/.elan/bin:$PATH"
cd "$root/../math"
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for file in Reflect Activity
do
  lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/$file.lean"
done
```

## Comparison and scope

* [Braulov, Filmus and Smal, v1, Definition 2.1](https://arxiv.org/pdf/2612.37676v1#page=5) give the pointwise weakening convention. [Filmus et al., v2, Theorem 4.17 and Proposition 4.18](https://arxiv.org/pdf/2302.06241v2#page=25) record the short parity refutation and affine partition route for Tseitin. Here the common rank and mass are priced across the entire list. The constraints include integer count failures invisible to the parity equation.
* Compare [Bun and Thaler, v3, Proposition 10](https://arxiv.org/pdf/1302.6191v3#page=11) for central symmetric interpolation products in a dual approximate-degree argument. Their centered spacing and extra neighbors yield decay. Formula (5) uses a displaced evaluation, the odd grid with a central node and the reflected denominator to control a product of link norms. [Filmus, v2, Theorems 3.1–3.2](https://arxiv.org/pdf/1406.0142v2#page=6) and [Filmus and Mossel, v5, section 6.1](https://arxiv.org/pdf/1507.02713v5#page=27) give background on harmonic spaces on slices. The exact kernel and signed-layer premises used here are the pinned calculations in [the moment proof](linear.md#one-law-for-linear-size-observations).
* [Nassimi and Sahni, 1982, opening and Figures 1–2](https://www.cise.ufl.edu/~sahni/papers/benesSetup.pdf#page=1) concern ordinary permutation routing. [Hong and Kung, 1981, Figure 2-1 and Theorem 4.1](https://www.eecs.harvard.edu/~htk/publication/1981-stoc-hong-kung.pdf#page=2) concern decomposition and input/output costs in FFT networks. The present substitution reverses selected logical edges using complementation in an equality of integer sums. Ordinary forward routing is needed only in the exterior copies and within the logical law.
* I checked published program and local history, semantic search and current public texts for signed mass, parity extensions, permutation networks and central interpolation. The academic graph reported S2AG CS of 10 November 2026 with citing years from 2020, Crossref to arXiv of July 2026 and arXiv metadata through 25 December. I sampled references and citations under preprint and published identifiers where available. The ITCS and CCC conference identifiers, one Bun and Thaler conference identifier and the December preprint had incomplete S2AG resolution. Several older reference sets were empty and local history reported staleness. These gaps leave priority open.

The immediate review target is (11), especially the order of the physical cutoff, the arbitrary activity multiplier and the interpretation of a bad exit row. A different open question is whether the full model also inherits the sharper rank order at mass linear in the number of first-link switches. The present proof loses that distinction when choosing $t$ from the absolute mass. The [mass obligation](../../../../../../OBLIGATIONS.md) still needs a conversion from a promised colour separator to a single-source identity at a controlled rank. This result establishes no such conversion and gives no unrestricted separation.
