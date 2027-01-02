# Scope, replays and prior work

## Verification coverage

I used revision `c01d4f5769b873f53e15ae2603b3fa43791c0d86` of `cc-marginal-quadratic`. The review record has SHA-256 digests for all nine pinned paths. I checked the bytes with `git show`. The pin preceded the parent's result record. The statement concerns `fold.md` and `switch.md`. I did not assess the different shared vector in `common.md`.

I reproduced the following checks on matching bytes.

* `fold.py` returned 87,380 raw pairs, 1,530 interior steps, 3,720 calibrations, field width 23,901,150, 1,200 masks, seven block replays and 393,216 cut readings. The large-width example uses arithmetic on selected inputs. No full large-width lift was built.
* `switch.py` returned 84 pure masks, 13,944 weighted pairs including 6,972 signed replays, and 3,486 altered inputs.
* `Fold.lean` verified the continuous chain, bit recovery and local product bounds. `Switch.lean` verified exclusivity, neighborhood membership and the bounded product. Lean 4.19.0 at trust zero printed at most `propext`, `Classical.choice` and `Quot.sound`. Exclusivity used no axioms.
* The sprint controls passed, including 5,120 conditional and cut identities and 87,380 ordered reflection pairs. The independent [affine certificates](tangents.md), [raw dimension argument](dimension.md) and [two-mask comparison](review.md#independent-adversarial-comparison) use no parent code. The system composition, exact row counts, support argument for general size and bounded-projection argument were checked by hand.

The model and imported dependencies below are at that same revision. Paths start at the [sprint](../../../../SPRINT.md), with `T` denoting `runs/clique-cut-jan02/tickets`. The last row is a comparison only.

| Path | SHA-256 |
|---|---|
| `MODEL.md` | `8a44bb0aca026336d09dd6d348f00e4dceab0cfcbfefc7059cd048aaa67ac79b` |
| `controls.py` | `71e81bcc8b4de483c528f7b664a16407b8a3d83b49c49332a93586c166c31530` |
| `T/cc-marginal-coupling/faces.py` | `22fd9158833d83c6b21704c9dce26f96c2be8988c823f8cd65258fb717594a33` |
| `T/cc-marginal-coupling/coupling.py` | `1e0517d67b27e4a35085f960f0a6cb829055b4c6011e9743dc8cedc13967e2a0` |
| `T/cc-marginal-selected/edge.py` | `bad2e2fb17263d2dd01aeac0e5a8b050840fc769aece70574a1cf3c626590957` |
| `T/cc-marginal-selected/edge.md` | `4bdedd31797cecdee227df1f63cedc79b88ced5af854d2d4b80bf170f33d1706` |

From the repository root on a matching checkout, the following replays both sets of checks. A comparison failure calls for reading the original bytes at the pin.

```sh
set -e
R=c01d4f5769b873f53e15ae2603b3fa43791c0d86
S=programs/geometric-complexity/sprints/clique-cut-separator
T="$S/runs/clique-cut-jan02/tickets"
P="$T/cc-marginal-quadratic"
D="$T/cc-check-squares"
for f in "$S/controls.py" "$T/cc-marginal-coupling/faces.py" \
  "$T/cc-marginal-coupling/coupling.py" "$T/cc-marginal-selected/edge.py" \
  "$P/fold.py" "$P/switch.py" "$P/Fold.lean" "$P/Switch.lean"
do
  git show "$R:$f" | cmp - "$f"
done
for f in "$S/controls.py" "$P/fold.py" "$P/switch.py" "$D/rows.py" "$D/span.py" "$D/masks.py"
do
  python3 -B "$f"
done
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in "$P/Fold.lean" "$P/Switch.lean" "$D/Carries.lean" "$D/Tangents.lean"
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$f"
  done
)
```

## Comparisons and attribution

* [Bogomolov, Fiorini, Maksimenko and Pashkovich, v2, Lemma 1, pp. 3–4](https://arxiv.org/pdf/1401.8138v2#page=3) give a logarithmic formulation for the polygon on consecutive parabola points. [Beach, Hildebrand and Huchette, v2, Theorem 2, p. 13](https://arxiv.org/pdf/2011.08823v2#page=13) identify a reflected Gray code in a mixed-integer model. The extra claim checked here is continuous recovery of **ordinary** digits when independent local upper bounds force equality at the square, with every external row charged. I used the preprint theorem locators. I did not reconcile numbering against the [first publication](https://doi.org/10.1007/s00454-015-9682-1) or the [second publication](https://doi.org/10.1007/s10898-022-01184-6).
* The clique incidence rank in [the lower check](dimension.md) is classical. See [Gottlieb, Section 5](https://www.math.purdue.edu/~gottlieb/Bibliography/5.pdf#page=5) and [Grosu, Person and Szabó, Theorem 2](https://arxiv.org/pdf/1306.2197#page=2). The carry argument accounts for the additional raw directions at a single mass, deriving the needed incidence case directly.
* [Deza, Laurent and Poljak, Theorem 2.4 and Corollary 2.5, p. 129](https://pure.uvt.nl/ws/portalfiles/portal/1216097/ConeIII.pdf#page=5) give the cut result on up to three vertices. [Maksimenko, abstract](https://www.mathnet.ru/php/archive.phtml?jrnid=fpm&option_lang=eng&paperid=1501&wshow=paper) describes the corresponding neighborliness of the Boolean quadric polytope. The [previous switching argument](../cc-marginal-selected/edge.md#the-cost-of-switching) already used exclusive labels and paid for a union. The present question charges a fixed selector and the physical reconstruction equations with only the decoded squares shared. Neighborliness alone gives no such row count. No external theorem is a premise for the verdict.

I searched program evidence, the historical index and papers with semantic and lexical variants of parabola reflection, bit recovery, incidence rank, exclusive labels and two-clique support. An older reflected quadratic identity and a dyadic hinge construction were related search hits. Neither was used as a premise. The local history index flagged itself stale. I also searched titles and sampled both citation directions under arXiv 1401.8138, 2011.08823 and 1306.2197 and their journal identifiers, both Gottlieb identifiers, the 1992 and 1993 cut records and the Maksimenko DOI. The graph uses S2AG CS v2 dated 10 November 2026, Crossref to arXiv July 2026, arXiv metadata through 29 December 2026 and selected updates including OpenAlex. S2AG restricts subjects and citing years to 2020 onward. The first polygon paper lacked S2AG references, the two Beach records were separate, and the Gottlieb and Maksimenko identifiers lacked resolved S2AG citation seeds. I used the 1992 cut text and did not reconcile the [1993 record](https://doi.org/10.1007/BF02988300). These searches and primary comparisons leave priority open.
