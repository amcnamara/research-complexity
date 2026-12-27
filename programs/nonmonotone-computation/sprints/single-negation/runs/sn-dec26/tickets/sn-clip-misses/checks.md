# What was tested and what is imported

I started at `81dd0907c253b071c51356de39639b4b885926ba` and had worked on the prior guard-domain, language and separator arguments. This is a **TRANSFER hand argument**. Independent review of the new bounds and priority remain open.

## The tests that changed the argument

* I expected the distinction between distinct labels and occurrences to matter and tried two independent uses of a single output. The duplication works with a different rule. The proof does not require that duplication itself be expensive. The [shared-label bound](controls.md) then showed that large overlaps are necessary somewhere for **every** inexpensive producer on the hard family.
* In the initial construction the other proof was to supply a special transversal. The [earlier one-hole test](https://github.com/amcnamara/research-complexity/blob/ced355db59f0d970b2753fd2e0915f477cdeb8a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sandwich/explicit.md#all-one-hole-matrices-including-both-uses-of-the-shared-wire) suggested checking the minimum true weight of the whole lower child instead. This eliminates an exceptional branch and works after arbitrary redesign of the child. The earlier [two tests](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/separator.md) transfer after removing the selector bits and changing the full decision to the clipped non-fitting function. The original easy decision on words alone would give no lower bound on decision size here.
* Dropping separation of the excluded sets breaks the rectangle test. On five labels take $`d=a=2,p=3,b'=4`$ with excluded sets $`Y=\{0,1,2,3\}, Z=\{0,1,2,4\}`$. The outside $`\{0,1,2\}`$ is a full threshold proof. Allowing a row to violate **some** fit accepts the row $`\{0,1,3\}`$ even though the union fits $Y$. Requiring one label outside **all** fits misses the row $`\{3,4\}`$. These are actual minimum supports of the lower child. This invalidates that particular factorization. It gives no lower bound against other rules.
* In the first length fixture one old input belonged to both excluded sets and the target ignored it. Pinning it to zero as in [the length proof](length.md) makes all surviving inputs essential. The test checks a change of answer for each input. The two fresh-label variants differ. In [the default-rule control](controls.md#a-superpolynomial-contrast-in-the-entire-price) a fresh label also needs sufficient weight, while in the length proof a single fresh label suffices.

## Related claims and versions

* [Fathi, Theorem 30, pp. 21–22](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=21) already bisects a matching interval to find a large ratio in positive cost. I checked the PDF against the [repository digest](../../../../../../../../metrics/2026-12-25-circuits/documents.tsv). The [logarithmic comparison](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md#an-independent-level-comparison) with a growing floor prices an exponent. Neither comparison by itself supplies inexpensive covers at the chosen split. The [earlier guard calibration](https://github.com/amcnamara/research-complexity/blob/c01cf9ae50b63048da90229dfb929cb9d47038e7/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-domain/prices.md#a-separate-conditional-calibration) uses the [degree-three matching premise](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L82-L94) to approach exponent two. I did not audit or use that premise for the refutation.
* [Cavalar, Kumar and Rossman v2, Definition 2.2](https://arxiv.org/pdf/2012.03883v2#page=6) use polynomial evaluations on the positive side. Here full polynomial graphs are negative tests. The [pinned moment calculation](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/moment.md) uses the centered-product method of [Cavalar, Fabris, Mukhopadhyay, Srinivasan and Yehudayoff v1, pp. 7–8 and Section 2](https://arxiv.org/pdf/2611.23109v1#page=7). Point contacts with different values require special treatment. I replayed the finite tests and the two-order identity.
* For the stronger result I used [Sheshadri v2, Theorem 1](https://arxiv.org/pdf/2608.07611v2#page=5), including its independence requirement, in [the conditional hit estimate](spread.md#the-two-tests). The [binary span test in the same paper](https://arxiv.org/pdf/2608.07611v2#page=7) likewise obtains negative inputs from hyperplanes. Affine inconsistency here is also a span test, since the last unit vector lies in the span of the selected augmented rows exactly when the equations are inconsistent. We use a growing field, a weight cutoff and a bound on **every** pairwise intersection to make the outside proof determine at most one fit. I checked the cited statement and parameter substitution, without auditing the external proof.
* [Jukna v3, Lemma 1 and read conditions](https://arxiv.org/pdf/2207.08701v3#page=7) distinguish supports of minimum terms and repetitions. Here the sets shared across an occurrence and its entire exterior determine the [budget recurrence](controls.md#every-small-producer-needs-many-distinct-overlaps). After that proof was published the [edge grouping argument, (7)–(10)](https://github.com/amcnamara/research-complexity/blob/51597226dc4dbe7db5cc4934343ecc575f7fe720/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-support-overlap/groups.md#two-quantitative-consequences) improved the exponent for the count of distinct crossing sets at one node from $`(\alpha-1)/3`$ to $`(\alpha-1)/2`$. Its [two-weight case](https://github.com/amcnamara/research-complexity/blob/6168695a1f102b864b844153ad164555e9844242/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-support-overlap/layers.md#two-consecutive-weights-already-suffice-for-failure-at-zero) obstructs cheap covers on one supplied producer, while a redesign is cheap there. The present price comparison allows all producers and support rules. It uses rectangle counts directly, with no inference from prime width.
* The [Cslib adjacent transfer](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.html) allows a nonmonotone target. [Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) treat clipping and fixed savings from a logarithmic budget. Theorems 6.1 and 6.3 address a separate class threshold. Our comparison charges the exact producer and support rectangles at a single threshold split and has a bounded power consequence.

I searched the scoped index and historical collections by proof context, support rules, clipping, repeated inputs, spread and monotone circuit bounds. Some historical vectors were stale. I searched public references and citations where indexed, including `2012.03883` and `10.1007/s00453-022-01000-3`, `2207.08701` and `10.1016/j.dam.2024.09.023`, `2507.16105` and `10.1145/3798129.3800824`, `2608.07611`, `2611.23109` and `2612.00464`. For `2608.07611` the local title was inconsistent, so I used the primary v2 text. The graph did not resolve the Zenodo DOI to a citation record. Offline coverage includes S2AG CS through 2026-11-10 with citing years from 2020, partial Crossref links from 2026-07, arXiv metadata through 2026-12-25 and selected OpenAlex updates. Neither citation coverage nor version matching is exhaustive.

## Reproduce from the checkout root

The finite replay uses the [shared support enumerator](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/compiler.py). The two old Python scripts below are regression checks on the proof imported by the first construction.

```sh
set -eo pipefail
td="$PWD/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses"
cpin=89c7b5c21b038e656f417e72c55e2bb2dc55deec
wire=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/compiler.py
git show "$cpin:$wire" | cmp - "$wire"
pin=27bef279a511d7d6216bec098340791024b7ec40
marker=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language
for file in construction.md moment.md separator.md producer.py moments.py Overlap.lean
do
  git show "$pin:$marker/$file" | cmp - "$marker/$file"
done
for file in moments producer
do
  python3 -B -Werror "$marker/$file.py"
done
python3 -B -Werror "$td/replay.py"
node graph/github_math.cjs "$td/"*.md
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for file in Clip Budget
do
  lean -t0 -DwarningAsError=true -j 2 --root="$td" "$td/$file.lean"
done
git -C "$td" show "$pin:$marker/Overlap.lean" | lean -t0 -DwarningAsError=true -j 2 --stdin
sand=ced355db59f0d970b2753fd2e0915f477cdeb8a8
w=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sandwich/Weight.lean
git -C "$td" show "$sand:$w" | lean -t0 -DwarningAsError=true -j 2 --stdin
```

After publication run `node --test graph/test_markdown_math.cjs` from the checkout root.

## Coverage

* [The replay](replay.py) enumerated 56 cases including 42 ordered pin pairs, two marker cases and two fresh OR cases. It checked 3,904 input assignments, 249,043 support-pair entries over 1,971 nodes with nonempty row and column sets, and 3,256 nonempty rectangles in the supplied covers. For a support-only rule, rows or columns with the same support have identical answers and the displayed covers pull back to all occurrences. The counts are for these finite witnesses. They do not estimate minima.
* The circuits used 1,891 gates in total. The replay recombined 6,662 distinct budget records in their respective circuits. On 183 root supports adjoining the fixed-one labels changed the fit test. The marker squares had 52 entries including 10 diagonal ones. The affine fixture checked 296 joint patterns on 125 assignments, including two remaining coordinates conditioned on a third. The fixture tests the independence identity below the asymptotic range.
* The [earlier moment replay](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/moments.py) checked 58,905 conditional products, 52,360 fourth moments, 38,416 contact patterns and 6,196 weighted histories. The [prior producer replay](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/producer.py) checked 4,194,304 inputs and 1,064,000 entries in its doubled circuit.
* Lean 4.19.0 checked [the clipped child identities, production, coverage, one-hole factors and default diagonal](Clip.lean), [budget safety and equality on the chosen occurrence and finite power selection](Budget.lean), the pinned [orders and duplicates](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/Overlap.lean) and [weighted count](https://github.com/amcnamara/research-complexity/blob/ced355db59f0d970b2753fd2e0915f477cdeb8a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sandwich/Weight.lean). Printed axiom lists were subsets of `propext`, `Classical.choice` and `Quot.sound`. The weighted count takes the spread implication as a hypothesis.
* The passage between actual circuits and proof supports, total resource accounting, the probabilistic and asymptotic arguments, the imported lower bound and the guard-domain consequence remain hand arguments. No numerical test of the large-instance asymptotics or independent verification is claimed.
