# Sources, controls and replay

**Status.** Hand proof with partial formal and finite checks. Independent mathematical review and priority remain open. I started at `ed7a621cf464679bcccc2da3aae79fa97da82eea` with prior exposure to both assigned controls. The successive records are the [threshold construction](https://github.com/amcnamara/research-complexity/blob/39835309c19e3209794a9b202524d101ceb90fbb/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-domain/lift.md), the [linear input bound](https://github.com/amcnamara/research-complexity/blob/1797697f1bb5d87de1cc32ed41703b88c3690a39/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-domain/linear.md), the [canonical table consequence](https://github.com/amcnamara/research-complexity/blob/c6926d4da0520c5b351ebfab753e58ac0ac30482/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-domain/canonical.md) and the [two optimized prices](https://github.com/amcnamara/research-complexity/blob/488a82fda263e14f04f2b8cf3e699afcdbbb57f6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-domain/prices.md). The separately reviewed one-miss result concerns pair identification. That verdict does not extend to this ticket.

## What is imported

* [The earlier overlap result](https://github.com/amcnamara/research-complexity/blob/54b4e8525fda1ce5e7d4d20fcfc61798b007e0d0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-overlap/result.md) supplies the code, balanced occurrence, distance and sign estimates for **required** pure inputs of an exact producer. Here the proof supply depends on a proposed error on a whole restriction. The guard is part of a new one-NOT source, and the active entries must encode the old data as well. See [the control comparison](prices.md#why-the-controls-pass) including the [pinned reversed guard](https://github.com/amcnamara/research-complexity/blob/6f04c334d1d8b8fe52f00103b441de39416cf5cd/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/reports/2026-12-26-090558-guard.md). [The sound-language normalization](https://github.com/amcnamara/research-complexity/blob/ed7a621cf464679bcccc2da3aae79fa97da82eea/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sound/wiring.md#normalization) works with arbitrary proof tags. Its extra branch need not respect support consistency.
* [Jukna v3, Lemma 1](https://arxiv.org/pdf/2207.08701v3#page=7) records the standard support and prime implicant relation. [Carme et al., Definition 2 and Theorem 2](https://arxiv.org/pdf/cs/0609015#page=7) concern actual residuals in a tree automaton. Arbitrary rectangle sides are permitted here. The [prior table check](https://github.com/amcnamara/research-complexity/blob/ed7a621cf464679bcccc2da3aae79fa97da82eea/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-pairs/review.md) explains when the stronger prime and product hypotheses are used.
* Compare [Frankl and Wilson, Theorem 1](https://www.cs.umd.edu/~gasarch/TOPICS/CRT/FW.pdf#page=2) and [Keevash and Long, Theorems 1.3 and 1.10](https://people.maths.ox.ac.uk/keevash/papers/franklrodl-journal.pdf#page=3), numbered 3 and 9 in [v1](https://arxiv.org/pdf/1402.6294v1#page=4). For the single prime distance we count pairs directly with the finite constants in [the proof](extract.md#finite-rectangle-estimate). The count has to survive fixing positions, forbidding equality on each remaining coordinate and prescribing the full data support.
* Binary inner product discrepancy is classical, as in [Lindsey's bound](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Communication/Discrepancy.html). For multiple output bits and linear combinations compare [Vazirani's communication argument](https://people.eecs.berkeley.edu/~vazirani/pubs/2com.pdf#page=5) and the [historical account in Barak, Impagliazzo and Wigderson](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/BIW04/biw.pdf#page=5). Here one fixed family of linear forms has to retain many active symbol coordinates on **every** possible set chosen in the gate argument. We use the product norm with inclusion-exclusion and give the counting proof in [linear.md](linear.md#a-common-square-for-all-colors).
* The upper estimates use the [prime number theorem](https://dlmf.nist.gov/27.12), [Batcher's sort](https://doi.org/10.1145/1468075.1468121), [Valiant's slice construction](https://doi.org/10.1137/0215037), [the earlier reverse comparators](https://github.com/amcnamara/research-complexity/blob/ed7a621cf464679bcccc2da3aae79fa97da82eea/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-nullity/nullity.md#extending-by-one-rank) and the [pinned binary product bound](https://github.com/amcnamara/research-complexity/blob/54b4e8525fda1ce5e7d4d20fcfc61798b007e0d0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-overlap/fixed.md#the-original-price). The latter includes the field operation costs. Ordinary dense multiplication gives the polynomial equivalence on its own. The [optional calibration](prices.md#a-separate-conditional-calibration) uses a fixed-loss premise separately. I inspected the external sparse statement, without rebuilding its proof.
* [Cslib's adjacent transfer](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.html) permits a nonmonotone attached bit. [Kardeş v1, Theorems 5.2, 6.1 and 6.3](https://arxiv.org/pdf/2612.00464v1#page=10) distinguish fixed savings from the general budget, a lower example and a separate class hypothesis. Neither supplies the miss price or the decision bound here.

I checked the scoped program and historical semantic indexes under proof supports, overlapping labels, guard agreement and one-hole covers. Historical vectors were stale. Offline searches included forbidden intersections and strong communication complexity, with reference and citation queries under `cs/0609015` and `10.1007/3-540-45007-6_13`, `2207.08701` and `10.1016/j.dam.2024.09.023`, `1402.6294` and `10.1090/tran/7015`, `10.1007/bf02579457`, `10.1137/0215037`, `10.1145/22145.22186` and `10.1007/bf02579325`. The graph has S2AG CS through 2026-11-10 with citing years from 2020, partial Crossref links from 2026-07 and arXiv metadata through 2026-12-25. The Keevash–Long journal identifier did not resolve locally. I compared the linked journal text and preprint. Several older papers lack outgoing reference data. The web and local checks are incomplete.

## Reproduction

Run from the checkout root in the pinned environment. The Lean import is built from the indicated Git object in a temporary directory.

```sh
set -eo pipefail
td="$PWD/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-domain"
root="$PWD"
python3 -B -Werror "$td/domain.py"
python3 -B -Werror "$td/tables.py"
guard="programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/reports/guard_checks.py"
git show 6f04c334d1d8b8fe52f00103b441de39416cf5cd:"$guard" | cmp - "$guard"
python3 -B -Werror "$guard"
ov="programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-overlap"
for f in fixed.py producer.py distance.py
do
  git show 54b4e8525fda1ce5e7d4d20fcfc61798b007e0d0:"$ov/$f" | cmp - "$ov/$f"
  python3 -B -Werror "$ov/$f"
done
node graph/github_math.cjs "$td/"*.md
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
python3 -B - "$td" "$root" <<'PY'
import os, subprocess, sys, tempfile
from pathlib import Path
d, root = sys.argv[1:]
with tempfile.TemporaryDirectory() as tmp:
    src = Path(tmp) / "Splice.lean"
    src.write_bytes(subprocess.check_output(["git", "-C", root, "show",
        "54b4e8525fda1ce5e7d4d20fcfc61798b007e0d0:programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-overlap/Splice.lean"]))
    os.environ["LEAN_PATH"] = tmp + ":" + os.environ["LEAN_PATH"]
    lean = ["lean", "-t0", "-DwarningAsError=true", "-j", "2"]
    subprocess.run([*lean, "--root="+tmp, "-o", src.with_suffix(".olean"), src], check=True)
    for file in ("Domain.lean", "Address.lean"):
        subprocess.run([*lean, "--root="+d, Path(d)/file], check=True)
PY
```

Run `node --test graph/test_markdown_math.cjs` at the root for the repository rendering tests.

## What was checked

* [domain.py](domain.py) checks both lifts over two old bits and three positions with four symbols. It enumerates 102 triples of increasing cofactors and guards with increasing answer and 445 valid languages on a producer with all true supports. Across both constructions there are 3,342,336 source and full-input cases. It tests clipping, coverage, restriction, comparators and forced supports. The strict thresholds give 104, 192, 192 and 96 forced banks for the four data supports. A constant threshold loses minimality. The address version gives 72, 40, 40 and 40. Each of three small squares has all eight colors among the pairs differing everywhere. The toy code tests semantics only. Integer comparisons cover parameters 3 through 128 without invoking the distance lemma for composite values.
* [tables.py](tables.py) loads the pinned table compiler. With a two-position bank the lifted example has 38 gates and 150 distinct proof supports. It retains width three and one column missing six entries. The test covers all 1,024 inputs and both pure pins, as well as the naive intersection control. On a three-vertex path the relaxed reversed-guard rule misses six of the 64 inputs. The separately pinned guard script checks 87,296 inputs at five sizes. The earlier [overlap fixtures](https://github.com/amcnamara/research-complexity/blob/54b4e8525fda1ce5e7d4d20fcfc61798b007e0d0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-overlap/checks.md#finite-checks) also replayed, including 262,144 input checks, 65,536 row subsets and 36,084 binary matrix products.
* [Domain.lean](Domain.lean) uses the pinned [Splice.lean](https://github.com/amcnamara/research-complexity/blob/54b4e8525fda1ce5e7d4d20fcfc61798b007e0d0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-overlap/Splice.lean). It checks the producer interval at the propositional level and uses the actual bank splice to bound pair capacity. From strict decrease, agreement on fixed coordinates, exactness, symmetry of the color, occupancy and collision premises and support consistency it forces the matrix entry, allowing the accepted witness to come from another branch.
* [Address.lean](Address.lean) proves the full-bank and data containment step, existence of an accepted proof of the identical support at the prescribed color, consistency after fixing a compulsory bank, and the numerical conflict bound given (11). Lean 4.19.0 returned only subsets of `propext`, `Classical.choice` and `Quot.sound` for the printed axioms.

The circuit interpretations and prices, code and color existence, grouping and density, spectral estimates, coverage of all physical gates on restriction, prime-table preservation and the end-to-end comparisons remain hand arguments. Finite checks establish no asymptotic lower bound.
