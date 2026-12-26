# Evidence for the change of language test

The starting revision was `bfcfe2e10563864c362e346dc29c8dd9fb3f4f52`. The first four proof notes were delivered at [the proof revision](https://github.com/amcnamara/research-complexity/tree/6580a1b5648c458f2513fa2e3244e467e70046e0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language). This is a hand refutation of both proposed fixed-producer bounds. I had prior exposure to the preceding argument. There is no independent review or priority claim here.

## Sources and comparisons

* [The shared table convention](https://github.com/amcnamara/research-complexity/blob/9bc66f9abda13c7922e3532a64207eb6dc195d97/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#two-kinds-of-table) puts every use of a physical wire in one matrix. Compare [Carme et al., Definition 2 and Theorem 2](https://arxiv.org/pdf/cs/0609015#page=7) on prime residuals of tree languages. Minimality in the class of residual automata would not lower-bound general positive circuits. We explicitly cover the ones and derive circuit cost by a separate argument.
* [The earlier control with an optional selector](https://github.com/amcnamara/research-complexity/blob/d97c17407d13f13445a188da151f135c21961c4d/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sound/controls.md) allows discarding the expensive answers. [The fixed-language result](https://github.com/amcnamara/research-complexity/blob/ced355db59f0d970b2753fd2e0915f477cdeb8a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sandwich/result.md) allowed suppression but its [explicit example](https://github.com/amcnamara/research-complexity/blob/ced355db59f0d970b2753fd2e0915f477cdeb8a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sandwich/controls.md#what-changes-on-the-explicit-source) had a cheap alternative language. Here all proof supports on the excluded tests have false answers. The earlier [weighted extension argument](https://github.com/amcnamara/research-complexity/blob/ced355db59f0d970b2753fd2e0915f477cdeb8a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sandwich/weight.md) still works. We use only point-value labels, draw one per group for the positive tests and bound the number of required intersection events using just two orders.
* [The earlier low witness, equation (19)](https://github.com/amcnamara/research-complexity/blob/dbec3a45a16b7f6eee1ff9d431ff248f1054b595/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-guard/witness.md) concerns exact existence on a band and a common construction over branch parameters. The [formula splice bound](https://github.com/amcnamara/research-complexity/blob/a063588e6e21daab76e7d6e3c41ff21db583644c/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-formula/splice.md) requires a cut with limited overlap in the simulator. Here a single instance forces the separation of two sets of inputs by every positive DAG. There is no restriction on reuse across the cut and no oracle query model.
* [Cavalar, Kumar and Rossman v2, Definition 2.2](https://arxiv.org/pdf/2012.03883v2#page=6) use polynomial values on the positive side. In our separator the full graphs are negative tests, with separate bits for different positions even at a common value. The [moment argument](moment.md) uses the centered-product and intersection method of [Cavalar, Fabris, Mukhopadhyay, Srinivasan and Yehudayoff v1, pp. 7–8 and Section 2](https://arxiv.org/pdf/2611.23109v1#page=7). Compare [Sheshadri v2, Theorems 1–2](https://arxiv.org/pdf/2608.07611v2#page=5) for equal-marginal subset coordinates with limited independence. Two different values at one field point here are incompatible. We count contacts by point and duplicate weights by exact label, conditioning on an interpolation core. The proof includes the required estimate.
* The [Cslib transfer](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.html) permits a nonmonotone target. [Kardeş v1, Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) concerns fixed additive savings from the general logarithmic budget. Theorems 6.1 and 6.3 address the separate class threshold. Our exact increasing decision has a linear positive implementation. The lower bound has an additional upper constraint on its replacement.

I searched the program and historical indexes under support languages, proof contexts, prime residuals, polynomial graphs, spread, limited independence and monotone approximation. Some historical vectors were stale. The offline sources included S2AG CS through 2026-11-10 with citing years from 2020, partial Crossref links from 2026-07, arXiv metadata through 2026-12-25 and selected OpenAlex updates. I checked references and citing records where available under `cs/0609015` and `10.1007/3-540-45007-6_13`, `2012.03883` and `10.1007/s00453-022-01000-3`, and the recent preprints above. Coverage of old citations and recent editions is incomplete. For `2608.07611` an inconsistent index title was set aside in favor of the primary v2 text. I did not resolve priority for the joint comparison.

## Replay at the checkout root

```sh
set -eo pipefail
td="$PWD/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language"
for file in producer moments
do
  python3 -B -Werror "$td/$file.py"
done
node graph/github_math.cjs "$td/"*.md
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for file in Forced Overlap
do
  lean -t0 -DwarningAsError=true -j 2 --root="$td" "$td/$file.lean"
done
pin=ced355db59f0d970b2753fd2e0915f477cdeb8a8
weight=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sandwich/Weight.lean
git -C "$td" show "$pin:$weight" | lean -t0 -DwarningAsError=true -j 2 --stdin
```

For the repository markup test run `node --test graph/test_markdown_math.cjs` from the checkout root.

## What was checked

* [Producer and covers](producer.py) uses $`q=5,d=1,L=2`$. The formula has 43 physical nodes including leaves and 200 proofs, with 80 compulsory acceptances and 100 optional ones. The checks compare every matrix entry to a rectangle union, including both possible hole occurrences in the doubled producer. There were 2,560 entries and 217 nonempty rectangles before the extra gate, then 1,064,000 entries and 146 rectangles over 44 nodes. These are particular covers.
* On all 4,194,304 raw inputs the smallest and largest allowed languages enabled 2,092,968 and 3,139,542 inputs respectively. There were 80 misses of $A$, 3,139,587 true inputs of $B$ and 3,139,567 of $f$. All 25 positives lost by the maximal language on $Q$ were recovered by doubling. The default language enabled 3,139,452 inputs. The check also tests low supports of pairs and the availability of self-pairing. A second test with $`q=11,d=2,L=2`$ finds 232,320 inconsistent words out of 234,256 and checks all 121 excluded affine graphs.
* [Conditional product checks](moments.py) use the field of order seven and one fixed evaluation. They check 58,905 products including 48,808 conflicts, then 52,360 fourth moments including 10,896 with an isolate. In the order check the first fixture using sets of size at most two had no pattern requiring reversal. With three-label sets included, 32,984 of 38,416 ordered quadruples have no isolates and 96 require reversal. Three disjoint singletons followed by their union give one such example. The weighted estimate was also tested on 6,196 histories for a small spread law. These fixtures test identities below the asymptotic range.
* Lean 4.19.0 checks [support implications](Forced.lean) including maximal acceptance, the replacement criterion, guard-zero invariance, the implication from retaining proofs of $A$, compulsory acceptance, separation and the union of two proofs. It also checks [the two orders and duplicate exponent](Overlap.lean) and the pinned [weighted count](https://github.com/amcnamara/research-complexity/blob/ced355db59f0d970b2753fd2e0915f477cdeb8a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sandwich/Weight.lean) assuming its spread-to-closure premise. The printed axioms are subsets of `propext`, `Classical.choice` and `Quot.sound`.
* The correspondence with circuit syntax, minimum producer count, cover sizes, field arithmetic, moment bound, spread-to-closure premise, local errors, shared gate accounting and asymptotic estimates remain hand arguments.
