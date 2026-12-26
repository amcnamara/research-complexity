# A quadratic degree requirement for polynomial real mass

[Surplus obligation](../../../../../../OBLIGATIONS.md) · [Full-board benchmark](../ge-surplus-cube/price.md) · [Ordering test](../ge-primal-degree/transfer.md)

**Receiving decision · candidate for review.** Reject the proposed extension of the ordering conversion to functional pigeonhole identities. The minimum degree for **any** identity is $`2n`$. At every fixed cap $Cn$ with $`C\ge2`$ the real mass is at least $`n!/(C-1)^n`$, while a polynomial price needs quadratic degree. All of this concerns a single signed vector on the entire Boolean $`2n`$ by $n$ board, including both signs of every additional literal, paying every fixed cell. There are no proof extensions or approximation.

The difference appears on partial matchings alone. The same signed measure kills both kinds of pair violations even with arbitrary multipliers. After deleting any empty row it takes the alternating difference on every injection of holes into the remaining rows. A literal mask must touch every assigned cell to survive. At low degree this leaves too few choices. The ordering normalization already fails because empty rows can overlap.

## What the bounds establish

| Resource or test | Finding and proof |
| --- | --- |
| Degree and mass | [Equations (1)–(6)](width.md) charge the empty terms even if other terms have unlimited degree. [Equations (7)–(9)](groups.md) supply integer lists. At $`2n`$ both minima lie between $`n!`$ and $`O(n^2 n!)`$. For $`2n\le D=o(n^2)`$ both log prices are asymptotic to $`n\log(n^2/D)`$. |
| Support | [Equation (10)](support.md) forces exponentially many distinct empty terms at any fixed linear cap, regardless of the largest coefficient. The mass result alone would constrain only support times peak. A factorial support lower bound with arbitrary real coefficients remains open here. |
| Ordering | [Equation (11) and controls](support.md) give exact ordinary price $`2^{2n}`$ for the common multiplier killing every empty-row violation when $`n\ge2`$. Disjointness restores the cheap first step. On boards with no empty hole there is a degree-$`2n`$ polynomial real identity. The claimed ordering overhead $`2^{O(\log n\,\log\log n)}`$ itself is too small to bridge the full-board gap. |
| Positive construction | [Equations (12)–(16)](windows.md) give degree at most $`n^2+3n`$, rational mass $`(3\sqrt{\pi}/2+o(1))n^{5/2}`$, at most $`2^{O(n)}`$ terms and $`O(n\log(n+1))`$ bits per coefficient. Short cyclic tests replace the dense layers. Collision terms correct the differences between adjacent layers. No polynomial integer price follows. |
| Reach of the dual | [Equations (17)–(20)](padding.md) require $`D\ge n^2/2-O(n\log n)`$ for any polynomial mass. Counting dummy extensions is essential. At $`\lfloor n^2/2\rfloor`$ the best lower bound from this design is only $`O(\sqrt n)`$. Matching the exponential rate of the largest response does not give an identity. |

The whole-cube benchmark at `1f8e9beb7eb49563fc90a5f8b2ceae552a44a402` and its [independent check](../ge-check-eight/review.md) at `18a4fce018db13d4aa7393dfa7f1f1cd96a1b0b7` supply the unrestricted lower comparison in (12). The negative degree decision and the upper construction do not depend on that lower comparison. The ordering comparison uses [the pinned argument](../ge-primal-degree/transfer.md) at `9318f471a171c8acfdc23f81676d5007264b76a6`. Its statement concerns all tournaments. The negative verdict here concerns transfer only.

## Predictions, dependencies and prior work

I started from `91cd5d49f310852509ec2cf114773a01badf3f6b`. Before testing I recorded a negative prediction, the competing possibility of averaging short violation corrections, and a signed test on partial matchings of varying size. I had worked on the unrestricted benchmark and seen the ordering assignment, sprint overview and commit titles. The initial test preceded inspection of the pinned ordering proof. I later recorded the rectangular density prediction after receiving the padding hint and before reading [the square report](https://github.com/amcnamara/research-complexity/blob/a94ac4a2a68179d0e0d20c14c3dc001ce4f541b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-055058-masks.md). These are receiving tests by the benchmark author. They do not constitute independent review.

* [Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), Definitions 5–9 and 13 and Proposition 12 give the coefficient model. Section 4 asks about surplus and ordering. Appendix B, Theorem 29 gives the plain construction used locally in (7). [The cover calculation](../ge-surplus-cover/cover.md) at `721c67d1d58d6af9bd7fed81f442adecbc923709` records the same split. Here we use it on overflowing groups to bound total degree.
* [Tripodo, version 1 of 27 November 2026](https://hexagonmath.org/pdf/2611.01187v1#page=6), Proposition 14, Lemma 15 and Corollary 16 give the unrestricted functional comparison. The count behind (13)–(15) is from Proposition 14. In Lemma 15 the kept and erased weights are two and minus one. Taking one and minus one instead annihilates untouched holes. The weights on positive matching monomials in (3) are already explicit in [CslibFrontier's assignment-equation design](https://www.cslib.io/cslib-frontier/CslibFrontier/Logics/Propositional/Algebraic/Nullstellensatz/FunctionalPigeonhole.html), which cites Beame and Riis §8 and Beame, Cook, Edmonds, Impagliazzo and Pitassi §§3–4. The test here prices both signs of every refinement of an empty-row **product**.
* [Mikša and Nordström, Theorem 4.10](https://arxiv.org/pdf/1505.01358#page=20) treats polynomial calculus and polynomial calculus resolution size for the standard functional CNF with $`n+1`$ pigeons. The number of monomials and the real mass at a literal degree cap on $`2n`$ pigeons are different resources. The repository's [earlier rectangle proof](https://github.com/amcnamara/research-complexity/blob/c84fca3f0a2f86ad10b3ac082ecdc31e100578ee/branches/which-even-matching-bounds-follow-from-the-rectangle-obstruction.md) also uses random restrictions and padded permutations to study signed support in an even matching encoding.
* The binary permanent estimate in (18) is classical. [Sra, Theorem 5.1](https://hexagonmath.org/pdf/2610.00731v1#page=10), [version 1 of 31 October 2026](https://suvrit.github.io/papers/gurvits/), explicitly gives the rectangular padding correction for general nonnegative matrices. Here its role is to price the extremal legal mask and show precisely why the functional loses its superpolynomial guarantee. No circuit conclusion from the source report is assumed or inferred.

**Priority remains open.** Program and semantic searches covered degree, total coefficient size, pigeonhole, rectangular permanents and entropy. The local academic snapshots include S2AG computer science data of 10 November 2026, Crossref links of July 2026 and arXiv metadata through 25 December. Both citation directions for [arXiv 2205.03577](https://arxiv.org/abs/2205.03577) gave 27 references and one indexed citing work on unary Sherali–Adams. The ICALP DOI lacked a resolved S2AG citation key. The [entropy paper](https://doi.org/10.1006/jcta.1996.2727) gave 18 indexed citing records and no indexed references. External searches located the rectangular preprint absent from the local title results. Coverage of recent editions and citations is incomplete.

## Verification and scope

* [width.py](width.py) inverts all positive matching moments and reconstructs deletion at every row through $`8`$ by $`4`$ on the listed shapes. For $`6`$ by $`3`$ it checks 9,139 canonical hole traces after deletion. Conflicting positives have zero response. Extra negatives in a hole already pinned positive can be removed on the signed support and only increase the budget if retained.
* [groups.py](groups.py) compiles every group size through $`n=4`$, checks source containment, degree, the full truth table on the first $`n+1`$ rows and the exact signed contributions. At $`n=4,b=2`$ the 1,321 occurrences give 1,001 distinct masks and peak six. [support.py](support.py) checks 32,896 two-hole graphs up to swapping holes, shared-row examples, the normalizer and the fixed-count control.
* [windows.py](windows.py) checks the local correction on every line and the compiled vector on every board through $`n=3`$. At $`n=3`$ all 262,144 inputs agree, with merged support 39,723, degree 13 and mass $`4778771/69120`$. The additional layer calculations through $`n=640`$ test the estimates at selected sizes.
* [padding.py](padding.py) exhausts the shapes $`3`$ by $`2`$, $`5`$ by $`2`$, $`4`$ by $`3`$, $`5`$ by $`3`$ and $`4`$ by $`4`$. It checks the extension factor, the concavity bound by integer powers and both moments at every mask size. At $`n=256`$ and degree $`32768`$ the fixed-size relative variance is about $`0.00684`$. The asymptotic rate follows by proof.
* [Degree.lean](Degree.lean) checks the fixed-injection alternating product and its Boolean response. [Layers.lean](Layers.lean) checks local algebra and the weighted layer cancellation given the incidence relation. [Padding.lean](Padding.lean) proves the bijection of extensions with bijections to unused rows and the resulting factorial. All nine declarations report only `propext`, `Classical.choice` and `Quot.sound`. Matching reduction, global mask enumeration in the argument, support concentration, grouped construction, incidence counting, entropy, asymptotics and bit accounting are hand proofs.

### Replay

Use the repository's Lean 4.19.0 and a built Mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. From the checkout root run

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-degree
(
  set -e
  for f in width groups support windows padding
  do
    python3 -B "$d/$f.py"
  done
  (
    cd lean
    export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
    for f in Degree Layers Padding
    do
      ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$f.lean"
    done
  )
  node graph/github_math.cjs "$d/"*.md
  node --test graph/test_markdown_math.cjs
)
```

## Next decision

Independently test (5) on refinements that force several empty rows, then try to break (15) at the first layer where window lengths change. The second test must include multiple marks per hole. For further transfer work the useful distinction is whether a cheap common normalization exists and whether a single test annihilates every short refinement across varying occupancy levels. A new lower bound beyond (20) must address the large all-negative masks that realize the peak. Further changes of the within-row graph alone leave this obstruction in place.
