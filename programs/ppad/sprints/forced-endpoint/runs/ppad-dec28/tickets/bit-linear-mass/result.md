# Linear mass requires linear affine rank on the switched count chain

**PROOF · mass · candidate.** Yes for both ranks. Let $S$ be the number of first-link switches, excluding the final comparisons. If the absolute real mass is $`O(S)`$, the joint rank on original terms must be $`\Omega(S)`$. This holds with **any one original violation per term in any link**, including a count discrepancy of two. Counting all readings of a charged proof with bounded-arity gates also gives minimum order $`\Theta(S)`$. Binary XOR definitions attain both orders simultaneously.

The [proof and model](packing.md) use one exact signed identity on all lifted inputs. A term fixes a forbidden lifted pattern and may add arbitrary literals. Original helper readings must be affine at consistent evaluation. The first rank counts their joint linear span, under substitution or after evaluating charged gates consistently. Charging adds full incorrect gate rows and requires equality for every assignment of the helpers. The second rank counts affine readings in every term, including wrong-row parents, outputs and refinements. Definitions are fixed, acyclic and reusable. Both lower bounds actually need only the mass on original terms.

## What changed

At the particular mass cap $`A\le CS`$ the lower bounds compare as follows. The constants can depend on $C$. In the last column take bounded arity.

| Allowed source on an original term | Joint rank on original terms | Joint rank on all charged terms |
|---|---|---|
| Earlier, odd first-link discrepancy | $`\Omega(S)`$ | $`\Omega(S)`$ |
| Earlier, arbitrary count or comparison failure | $`\Omega(S/(\log n\log\log n))`$ | $`\Omega(S/\log\log n)`$ |
| Here, arbitrary count or comparison failure | $`\Omega(S)`$ | $`\Omega(S)`$ |

The middle row uses $`t=\lceil\log_2(4CS)\rceil+1`$ in the earlier full bound. The improvement comes from recovering a factor of order $`\log n\log\log n`$ for the first estimate and $`\log\log n`$ for the second. At this budget the second conclusion already follows from $`r_{\rm all}\ge r`$, even without the arity restriction. The separate charged proof gives the stronger dependence on the cutoff in (6), which matters for growing mass budgets.

The [odd-discrepancy proof](../bit-affine-budget/result.md#how-the-rank-changes-with-the-mass-budget) at `efc654e0d43fa6c78920a184b929d8b36dd50a33` gave these orders when each term forced an odd discrepancy in the first link. A change from zero to two preserves parity. The [full-violation estimate](../bit-even-violations/threshold.md#finite-form) at `68459ded0026aeff2f53e06d6feadd1285b29908` allowed this change but tested just one choice of windows. It needed the width cutoff $t$ to exceed the logarithm of the **whole** mass.

Here we pack disjoint choices of windows. In each test, the unrounded cutoff checks the mask only in that test's unmarked sites. Round all cutoffs using the same representative within $t$ sites of the frequency if one exists in the common space. This preserves the entire translated spectrum of a narrow cube or discards it all at once. A wide cube touching $b$ sites can affect at most $`b+t`$ tests **per frequency** after subtracting the exterior zeros in [equation (3)](packing.md#cost-summed-over-all-tests). This charges the sum over all tests without multiplying the loss by the number of windows. An arbitrary activity parity is covered by the signed moment estimate before taking absolute values.

Thus $t$ can be fixed at linear mass. More generally [equation (8)](packing.md#consequences-and-matching-witnesses) gives matching rank orders $`\Theta(S/(d\log_2(d+2)))`$ and $`\Theta(S/\log_2(d+2))`$ at total mass $`S\,2^{O(d)}`$ for $`1\le d\le n^{1-\varepsilon}`$ at fixed $`0\lt\varepsilon\lt1`$. The same proof works along any sequence $`1\le d=o(n)`$. Its size requirements are $`4096N\le n`$ for $`N=O(d)`$ and at most $m$ directions in a batch. Both hold eventually. The upper bounds use a new choice of shared space.

### An explicit budget

Take $`n\ge2^{43}`$, $`t=128`$ and $`N=2^{31}`$. Then $`h=45`$, $`q=1023`$ and $`q-t+1\ge512`$. Since $`S\lt512mM`$ and $`\lfloor m/h\rfloor\ge m/(2h)`$,

```math
W\ge \frac{S}{45\cdot 2^{55}}.
```

At $`A\le2^{56}S`$ the mass term in (5) and (6) is at most $`514\cdot2^{-72}S\le W/2`$. Hence $`r\ge W`$ and $`a r_{\rm all}\ge256W`$. Here $a$ bounds the number of direct original inputs of a charged gate.

For comparison, take two positions per batch in [the binary construction](../bit-affine-budget/batches.md#charged-realization) at `445f5772c4eb338687d2c400dfc0ed4645c09be7`. Its $`L=R+1`$ slabs give $`LM\le4S`$. There are at most $`20LM`$ gate toggles at width at most 40. The original list costs at most $`(S+M/2)2^{17}`$ units. Thus even before collection the total is less than $`2^{47}S`$. This illustrates a common budget. The constants are loose.

## Evidence

I wrote the preceding extension, affine-budget and even-violation arguments. I recorded this exposure and predicted both linear bounds before comparisons. I then recorded the joint rounding test before the finite experiments. These are dependent deductions. The [independent review of the base construction](https://github.com/amcnamara/research-complexity/blob/5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seventeen/review.md) covers the unextended lower bound. The present proof uses the candidate [activity estimate](../bit-even-violations/activities.md), [folded routing](../bit-even-violations/fold.md) and [local row argument](../bit-affine-budget/charges.md). Their precise roles and revisions are in the proof.

[Packing.lean](Packing.lean) checks agreement on ties (`flat`), counting disjoint sets charged by one support (`pay`), and the weighted subtraction and sum in (3)–(4) (`widePrice`). The last takes the translated and rounded support conditions, exterior zero and moment bounds for the retained frequencies as hypotheses. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for each declaration. The Fourier expansion and lift, signed law, substitution, application to ranks and matching construction remain hand arguments.

[stress.py](stress.py) checks the cutoff independently of the large logical chain. Each of $K$ artificial switches has its own window on the input pair. For test $j$, start with weight one on all zeros. Add two assignments of weights $`\pm2^{-32}`$ with a count change from two to zero at $j$ and all other switches correct. Their thirteen activity bits differ at one position. Use uniform private lifts. The shared readings include a parity meeting all windows and a second dense parity whose difference from the first is supported on eight sites. At $`t=4`$ this gives exact ties.

* For a fixed lifted failure, the two exceptional weights cancel. The unrounded local cutoff alone gives absolute sum $`1/64`$. The rounded cutoffs give zero. Multiplying by the thirteen-site activity sign exposes both exceptional weights, giving $`2^{-35}`$ in total.
* Fix one additional lifted pair to a preimage of zero. The global cutoff keeping all frequencies within $t$ sites of the common space gives $`K/1024`$. The rounded cutoffs give $`1/1024`$ for each of $`K=11,23,47,95`$. The global cutoff charges even the exterior switches because it removes the top full-pair frequency everywhere.
* At $`K=11`$ the test concentrates on one exit at a time, with and without a marked input. It checks 6144 combinations of masks, full and partial lifts, and refinements. Of these, 2664 give positive summed absolute value. Direct conditioning agrees with the uncut Fourier calculation. The script also checks the rounding constants at 4096 scales and three physical sizes each.

I also reran [the earlier checks of the law and substitution](../bit-even-violations/result.md#reproduction) and the [upper-list and local row checks](../bit-affine-budget/result.md#evidence-and-scope) against the published bytes. They passed, including 272 compatible failed exits, 175104 local observation tests and the smallest upper example with all 512 copies. These are finite checks of supporting arguments.

Replay the new evidence from the repository root with the sibling math checkout.

```sh
set -eo pipefail
root="$PWD"
work="$root/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-linear-mass"
python3 -B "$work/stress.py"
node graph/github_math.cjs "$work/"*.md
node --test graph/test_markdown_math.cjs
export PATH="$HOME/.elan/bin:$PATH"
cd "$root/../math"
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/Packing.lean"
```

## Related results and limits

* [Braulov, Filmus and Smal, v1, Definition 2.1](https://arxiv.org/pdf/2612.37676v1#page=5) give the exact pointwise clause-weakening framework. The present costs use absolute real weights and joint affine rank, with separate rules for helper consistency and gate errors.
* [Filmus et al., ITCS 2024, Theorem 3.11 and Proposition 3.12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol287-itcs2024/LIPIcs.ITCS.2024.48/LIPIcs.ITCS.2024.48.pdf#page=13) and [v2, Theorem 4.17 and Proposition 4.18](https://arxiv.org/pdf/2302.06241v2#page=25) give the short Tseitin route through tree-like parity resolution to affine partitions, citing Itsykson and Sokolov for the refutation. Those size bounds impose no joint rank budget.
* [Efremenko and Itsykson, CCC 2025, Lemma 13](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.8/LIPIcs.CCC.2025.8.pdf#page=11) recall a closure bound using dimension of a space of linear forms. Here the union of supports of short vectors ensures that close representatives agree away from the marked sites. The extra estimate is on the sum of the absolute functional values across disjoint windows.
* [Besselman et al., CCC 2025, Theorem 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.16/LIPIcs.CCC.2025.16.pdf#page=2) and [v2](https://arxiv.org/pdf/2412.06552v2#page=2) lower-bound randomized parity-query cost for several instances using discrepancy. Here the disjoint tests act on **one** signed identity and may share the same activity variables. No query algorithm or product distribution is assumed.
* I searched the published programs, archive and semantic index for switched counts, common parity rank, signed hitting, affine partitions and Fourier mass. The [affine indicator result](../bit-affine-terms/result.md) prices the colour function on promised printed descriptions with separate, unrestricted affine systems per term. It has no clause source requirement. I sampled references and citations under the available conference and preprint identifiers and inspected primary statements. The academic graph reported S2AG CS of 10 November 2026 with citing years from 2020, Crossref to arXiv of July 2026, arXiv metadata through 25 December and some OpenAlex updates of 26 December. Local history reported staleness. The ITCS hitting and CCC direct-sum DOIs and the December preprint lacked resolved S2AG records in these lookups. Priority remains open.

The [mass obligation](../../../../../../OBLIGATIONS.md) still needs a reason that a separator of promised colours yields an exact single-source identity at the relevant **joint** cost. For example, linear mass and sublinear original rank would contradict this result. A semantic term agreeing with a colour can merge many sources. No such transfer or unrestricted separation follows here.

The first review target is the use of exterior zero in (3) when $u$ contains a large parity on activities. A separate test is to add one shared arbitrary Boolean reading **alongside** the affine ones under substitution. Freezing it to zero or one gives two sums $`F_0,F_1`$ on the same affine span. At each input at least one is one. The [elimination argument](../bit-extensions/projection.md#three-elimination-tests) gives $`F_0+F_1-F_0F_1=1`$ with the same rank and mass at most $`2A+A^2`$, since every product of two terms still fixes a forbidden pattern. At linear starting mass this gives only the middle row via the polynomial-mass estimate. Whether the linear rank bound survives that one extra reading is a different question.
