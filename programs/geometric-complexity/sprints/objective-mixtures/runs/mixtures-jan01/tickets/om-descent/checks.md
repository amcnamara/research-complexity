# Evidence for the two-vertex restriction

The [proof](descent.md) at `4aef676d788d393b28c8f868f1b17cd30f6bee69` applies only on the stated mixture family. This is author verification.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-descent
python3 -B "$d/check.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Descent.lean"
)
node graph/github_math.cjs "$d/descent.md" "$d/checks.md"
```

[Exact checks](check.py) test 100 direct cases, 16,400 pyramid entries and 320 final entries in a separate signed fixture with 189 tight masks. This last fixture uses 14 physical labels and three logical bits. Two signed arrays are combined with their negatives. One array has unit mass and the other has a nonzero third moment despite small first and zero second moments on the logical bits. This makes the pair error necessary in the displayed reading. Both signs of the correction occur. Both extreme columns are used. A fifth column loses at the first average but wins outright at all eight corrected tests before mixing them back toward that average. The common perturbation preserves all required losses, including the fifth column's positive loss. This tests the identities with local inputs to (8)–(12), far below the sufficient size in (4).

[Lean 4.19.0](Descent.lean) checks the product and complement equalities, arbitrary finite cancellation, the mass bound, the use of two extrema with an actual minimizer, and the last nonnegative factorization. The latter constructs a dictionary on two copies of the old indices, two copies of the pair set and a singleton. The six printed axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. The declarations assume their local relations. Choice of a generic mixture, persistence under perturbation, the spectral input, simultaneous realization of the masks, asymptotic parameters and the external rank inequality are outside this Lean file.

## Comparison and coverage

The nearest project arguments and the change of quantifiers are listed in [Consequences and boundaries](descent.md#consequences-and-boundaries). The signed-coordinate sampling estimates and anchor trick are earlier work. The substantive step tested here is cancellation **on the exposed negative differences by mixtures**, allowing a separate bounded correction on the target words. Simply assuming an image contained in the positive sum would strengthen the numerical premise. Testing signs or exposing only one endpoint could miss the second group.

The quantitative external input is [Braun and Pokutta, Common Information and Unique Disjointness](https://doi.org/10.1007/s00453-016-0132-0), using the [23 June 2016 ECCC revision, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) for the complete shifted matrix. The [Kaibel–Weltge proof, version 6, Lemma 2 and following induction](https://arxiv.org/pdf/1307.3543v6#page=3) applies to exact zero entries and does not replace that input. The [project entropy check](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/entropy.md) at `676dbacef24cfc41c31edfe48084f5c79a2e8301` gives a separate route to the required product bound.

I compared the programs shard, legacy lexical and semantic matches and local academic records on successive restrictions, common winners, anchor reduction, correlation extension complexity and shifted unique disjointness on 1 January 2027. The legacy local shard flagged staleness. Academic coverage includes arXiv 316 with changes to 29 December, the CS portion of S2AG from 10 November 2026, July Crossref links and selected updates. I checked citation and reference samples for arXiv `1307.3543`, DOI `10.1007/s00454-014-9655-9` and DOI `10.1007/s00453-016-0132-0`. The FOCS identifier `10.1109/FOCS.2013.79` did not resolve locally. Older references are sparse and the ECCC locator is the edition used. This is partial source coverage, with priority open.
