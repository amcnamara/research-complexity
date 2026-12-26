# Evidence and scope

The starting main revision was `cd903bc313005e0f04fed9c24720b74d6f6834fd`. The [matching argument](sandwich.md) was first delivered in `5fb8d561fbf928bf6ca6dcaec4252c6f13959deb`. The [explicit construction](explicit.md), [separator](separation.md) and [moment bound](moment.md) were first delivered in `509e980ee9df7c8ae70e5bc2e9e28e29842d9ccc`. This is a hand refutation of the proposed comparison with the supplied language fixed. It has no independent verdict here.

## Prior comparisons

* The [preceding assignment](https://github.com/amcnamara/research-complexity/blob/d97c17407d13f13445a188da151f135c21961c4d/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sound/result.md#the-decision-at-the-proof-cut) left precisely this suppression test. The [controls](controls.md) show why an optional selector and the reversed guard do not suffice. The issue here survives discarding arbitrary optional answers as long as the new bit stays below the supplied one. The [one-miss equivalence](https://github.com/amcnamara/research-complexity/blob/005526c2a70f35229216dd9be868ea4bd5f71be2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-pairs/review.md) has different hypotheses on the language and on prime tables.
* For the table argument the [dense matching theorem](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Monotone/BipartiteMatching/Asymptotic.html) in the Razborov range suffices. The stronger [Cavalar et al. v2, Theorem 1](https://arxiv.org/pdf/2507.16105v2#page=1) uses the same dense board. The explicit obstruction does not require either lower bound.
* [Cavalar, Kumar and Rossman v2, Definition 2.2](https://arxiv.org/pdf/2012.03883v2#page=6) use polynomial values for a positive distribution. Their [Section 3.2](https://arxiv.org/pdf/2012.03883v2#page=14) treats clique sunflowers. Here the polynomial gives the **negative** data coloring and the raw marker values simultaneously. Any $d$ revealed markers identify the same polynomial. The added inputs must remain visible throughout the lower bound. Applying an ordinary graph separation theorem after deleting them would miss this issue.
* The high moment method itself has a direct precedent in [Cavalar, Fabris, Mukhopadhyay, Srinivasan and Yehudayoff v1, pp. 7–8 and Section 2](https://arxiv.org/pdf/2611.23109v1#page=7), including the intersection graph, centered products and accounting for overlaps by spread. [Sheshadri v2, Theorems 1–2](https://arxiv.org/pdf/2608.07611v2#page=5) treats bounded independence of equal-marginal subset coordinates. Our marker indicators at a common position are mutually exclusive. The [calculation here](moment.md) joins terms on common field points but charges a factor of $q$ only on exact repeated labels. It handles the color test jointly and uses different extension weights for vertices and labels. It is a direct argument, with no sharp spread threshold claimed.
* The [Hall review](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md#closure-and-the-gate-count) already extracts spread fibers by counting minimal extensions. See [the weighted variant here](weight.md) for a single sum covering all sizes at once. [Krajíček and Oliveira v3, Theorem 2](https://arxiv.org/pdf/1704.06241v3#page=3) impose conditions on rectangles concerning local oracle gates and positive-negative input pairs. The matrices of this ticket concern proof splices and have no locality or incidence cap.
* The [additional blocks](blocks.md) use the [published promise split](https://github.com/amcnamara/research-complexity/blob/2e399568bf49e9774f1a4354faca31b40bea4214/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-pins/packing.md#a-promise-version-of-deleting-negations) and [Cruz, Lemma 1 and Theorem 2](https://eccc.weizmann.ac.il/report/2026/361/download/#page=2). The predicted disjoint OR loss matches that earlier extraction. The application here shows how the **same single source negation** forces the product promise for every increasing bit in the interval. Dropping monotonicity of that bit defeats the implication.
* [The Cslib adjacent transfer](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.html) allows a nonmonotone attached function. [Kardeş v1, Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) allows any fixed additive saving from the logarithmic budget for increasing functions with short ordinary circuits. The saving in the many-block obstruction grows with the length. Theorems 6.1 and 6.3 address the separate class question, the latter under a containment premise. None of the comparisons here yields a jump between adjacent decision minima.

I searched the program and historical indexes for proof languages, shared wires, residuals, rectangle covers, Hall and clique separators, limited independence, spread, local oracles and repeated disjunction. Some historical vectors were stale. The academic indexes covered S2AG CS through 2026-11-10 with citing years from 2020, arXiv metadata through 2026-12-25, partial Crossref to arXiv data from 2026-07 and selected OpenAlex updates. I checked available references and citations under arXiv `2012.03883`, `1704.06241` and `2507.16105` and their published identifiers `10.1007/s00453-022-01000-3`, `10.4086/cjtcs.2018.001` and `10.1145/3798129.3800824`, as well as `2608.07611`, `2611.23109` and `2612.00464`. Recent coverage is incomplete. An inconsistent title match for `2608.07611` was discarded in favor of the actual v2 preprint. A broad author query ran out of index memory. The narrower title query missed Cruz, whose text was available through the indexed ECCC PDF. I did not reconcile every proceedings version. Priority of the combined result is open.

## Replay from the checkout root

```sh
set -eo pipefail
td="$PWD/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sandwich"
for file in check field local
do
  python3 -B -Werror "$td/$file.py"
done
guard=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/reports/guard_checks.py
git show 9bc66f9abda13c7922e3532a64207eb6dc195d97:"$guard" | cmp - "$guard"
python3 -B -Werror "$guard"
node graph/github_math.cjs "$td/"*.md
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for file in Assign Cover Weight Blocks
do
  lean -t0 -DwarningAsError=true -j 2 --root="$td" "$td/$file.lean"
done
pin=2e399568bf49e9774f1a4354faca31b40bea4214
split=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-pins/Sections.lean
git -C "$td" show "$pin:$split" | lean -t0 -DwarningAsError=true -j 2 --stdin
```

For the repository rendering check also run `node --test graph/test_markdown_math.cjs`.

## What passed

* [Matching replay](check.py) uses a two by two board and two marker positions, below the asymptotic marker count. It checks 20 nodes, 29,696 entries including both occurrences, 57 rectangles after dropping empty ones and merging leaf covers, and all 1,024 inputs. There are 18 misses, 126 words in their upward closure, 158 words enabling this language and 162 enabling the relaxed language. Among 414 distinct restrictions of circuits of at most two gates, 29 cover the required positives. Of 6,561 tables, 2,500 defeat all 29 on the selected zeros. This also checks the elementary size inequalities at the actual marker count for $`4\le m\le512`$.
* [Field replay](field.py) uses $`q=13,k=3,d=2`$ to test the identities separately from the asymptotic range. It checks 1,014 marker bases, 27,378 missed positives, 169 excluded words, 739,206 exteriors and 8,382 single-label extensions of excluded words enabling the producer. On a second field of order seven it tests all 21 restrictions to five points, 7,315 fourth-moment tuples including 1,782 with an isolate and 4,944 with conflicting marker values, and 4,495 weighted touch histories. With one fixed core evaluation and two additional vertex tests, four colors give $16/49$, below the large-field half bound. Six colors give $28/49$. This adverse control is retained. The [explicit parameter margins](weight.md#a-sufficient-range-for-the-hand-estimates) use large primes only.
* [Local replay](local.py) on the first field checks 138 realizable polynomial fits, 278 row types including the two no-fit types, 276 primes in each direction, a 36-rectangle cover and a low-support identity of order 27. The pinned reversed-guard replay checks 87,296 full words for sizes four through eight.
* Lean 4.19.0 checks [selection against all competitors](Assign.lean) from the restriction and cardinality premises, [uniqueness, rectangle factorization and second proof availability](Cover.lean) with the stated marker and support hypotheses, [the weighted count](Weight.lean) from the spread-to-closure hypothesis, and [the forced product promise](Blocks.lean) from the block tests and monotonicity. The earlier `PinnedSections.split_or` replay checks the logical split. The declarations report only subsets of `propext`, `Classical.choice` and `Quot.sound`.
* The translation to circuit syntax, counts, interpolation, distributional estimates, closure hypotheses, DAG error bounds, exact cost transfers, prime comparisons and asymptotic arithmetic remain hand proofs. No end-to-end formal lower bound or independent assessment is claimed.
