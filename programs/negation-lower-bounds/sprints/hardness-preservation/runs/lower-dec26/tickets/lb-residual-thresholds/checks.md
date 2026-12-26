# Evidence and scope of verification

## Replay

Run in the repository root without Python optimization. The only earlier Lean file imported is [Pivot.lean](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/Pivot.lean). The compiled files go into a temporary directory.

```sh
set -e
tickets=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets
d="$tickets/lb-residual-thresholds"
prev="$tickets/lb-residual-full"
git diff --exit-code bd5d61b1c8e2339ef3d33c1a06221582cefdad72 -- "$prev/Pivot.lean"
python3 -B "$d/audit.py"
(
  cd lean
  "$HOME/.elan/bin/lean" --version
  python3 -B - "../$prev" "../$d" <<'PY'
import os
import subprocess
import sys
import tempfile
from pathlib import Path
prev, current = (Path(s).resolve() for s in sys.argv[1:])
lean = [str(Path.home() / ".elan/bin/lean"), "--trust=0", "-t0", "-DwarningAsError=true"]
with tempfile.TemporaryDirectory() as tmp:
    for folder, name in [(prev, "Pivot"), (current, "Colors")]:
        subprocess.run([*lean, f"--root={folder}", "-o", f"{tmp}/{name}.olean",
                        str(folder / (name + ".lean"))], check=True)
    for name in ["Thin", "Slots"]:
        subprocess.run([*lean, str(current / (name + ".lean"))],
                       env=dict(os.environ, LEAN_PATH=tmp), check=True)
PY
)
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

## What Lean checks

Lean 4.19.0 checks the following nine declarations with `#print axioms`. The output for these and the four earlier declarations in `Pivot.lean` uses only subsets of `propext`, `Classical.choice` and `Quot.sound`.

* [Colors.lean](Colors.lean) proves `plenty`, `assign` and `simultaneous`. With an explicit list of labels and covering list of answer vectors, (1) gives enough distinct winning witnesses for all labels in a single color. Under (2), the same losing word gives (3).
* [Slots.lean](Slots.lean) checks monotonicity of counts (`cnt_le`) and the one-point comparison for each slot (`keep`). The hypotheses are the hole and background properties, unwired point, short OR hit and intersection bounds. Use cut $`\lfloor u|A|/2\rfloor`$ for each long slot, with $`|W_i|\le k`$ giving the trivial bound above size $`2k/u`$. Use lists without repetitions for subsets and empty supports with levels zero or one for constants. The theorem `compare` applies these comparisons to every supplied slot and every increasing readout, then uses `simultaneous`.
* [Thin.lean](Thin.lean) checks the independent sampling count in (12), using finite lists for the original experiment and the independent list draw. Use a rational fixed density and repeat outcomes according to multiplicity to represent finite rational laws. For one observer and row, the exceptional event of a slot includes the cap (11), and its points are the intersection of the support with that row. If there are at most $q$ slots, each slot has at most $B$ exceptional experiments, each exception has at most $M$ points, and $q$ times the number of draws containing any specified point is at most $p$, then there are at most $`MpB`$ bad pairs of experiment and draw. Here $B,p$ denote counts local to this lemma. The proofs `hits`, `slot` and `thinning` allow arbitrary dependence between slots, including the same points reused in many slots. Divide by both list lengths and take $p$ equal to $`4h_0`$ times the number of draws. The bound cancels $q$ even at its smallest scale.

The estimates producing those hypotheses, [the earlier embedding](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/embedding.md), the positive circuit transfer, the affine control and the instantiation at the seed are hand arguments. The [earlier score induction](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/Extract.lean) applies since its only leaf assumptions are that current score dominates both answer and base score. No end-to-end formal verification or independent review is claimed.

## Exact finite controls

[The Python checks](audit.py) evaluate the polynomial image seed exactly at two small parameter choices. Neither choice asserts a length on the asymptotic schedule.

At $`m=13,k=4,c=2`$ the qualifying sets are the 78 nonconstant four-term progressions. There are 247 maximal losers. Each of two actual high words uses two fixed ones, nine three-point line majorities over the plane of order three, and two pair tests off the plane. The first uses ORs and the second uses ANDs with its plane shifted by four positions.

* Over 8,192 inputs the two answers have respectively 1,232 and 611 false positives and 118 and 729 false negatives. There are 4,322 and 7,906 pivotal edges. Each answer depends on all 13 positions and **each of the nine line slots** can change the answer while every other supplied bit stays fixed.
* For each plane and every one of the $`9\cdot12`$ point and singleton replacement choices, some input witnesses (14). With sets of size two, 88 and 50 of the $`9\binom{12}{2}`$ choices have no such witness. These tiny examples test the quantifier order. [The asymptotic construction](plane.md) separately uses the extra guard inputs and sparse pivotal contexts.
* Of the 19,266 extreme pairs, 17,743 order both actual answers and just 1,296 order both entire supplied words. Adding a fresh high word that forces the first two positions to one and copies the rest, 14,748 pairs order all three answers. The majority has constant score two and makes 1,047 errors.

At $`m=65537,k=6,c=3`$ use five disjoint three-point witnesses and a 12-point background. Four triples come from the [previous finite control](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/audit.py). By enumerating the $`27^3`$ possible initial triples of values and continuing with constant second differences, the code verifies that these five witnesses are the only qualifying supports in the entire 27-point set. All tested inputs and supplied words are contained in it. Each high word has three fixed ones and uses ORs and threshold-two tests on triples. An input position outside those 27 points in some triples is a raw argument that happens to be absent on these probes.

* The answer colors in order are $`11,11,10,01,00`$. On all $`2^5`$ deletion patterns the designated witness comparison holds in each of five rows, with 56 of 160 strict at the answer. Giving the two equal-color rows different labels produces the required common loser.
* Four of the 160 answer comparisons **fail** if one keeps the entire losing word and refills its selected hole as the winner. Omitting the background on the losing side gives 96 failures. An initial choice of two repeated slots on the last row failed data domination 32 times while all designated answers were still ordered. The code retains that trial and then checks a choice with full data domination.

## Prior comparisons and search limits

* [Kardeş v1, 30 November 2026, §3 before (3)](https://arxiv.org/pdf/2612.00464v1#page=6) gives the image predicate and parameters. [Theorem 3.2 and (6)](https://arxiv.org/pdf/2612.00464v1#page=7) give the family at the ambient length. The preprint supplies the model. Its negation bound is not used to infer the new comparison. [Cavalar, Kumar and Rossman v2, 5 August 2022, Definition 2.2](https://arxiv.org/pdf/2012.03883v2#page=6) and [Lemmas 2.10–2.18](https://arxiv.org/pdf/2012.03883v2#page=7), also [Algorithmica](https://doi.org/10.1007/s00453-022-01000-3), use a uniform polynomial image and a uniform negative mask. We rely on the pinned [small density transfer](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/transfer.md) for a union of a fixed number of images. The [pinned dependency record](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/checks.md#sources-and-comparison) tracks its sampling and closure inputs. The [Cslib Frontier source](https://github.com/cslib-community/cslib-frontier/blob/5e232e88820c060d511553d42682003091bc816a/CslibFrontier/Computability/Circuit/Monotone/RealWPluck/HarnikRazLowerBound.lean#L130) uses [polynomial graphs](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Monotone/RealWPluck/HarnikRazLowerBound.html). This does not verify the private set argument for the unlabelled images here.
* The short OR argument uses [Aldridge v2, 16 May 2018, Lemma 4 and Theorem 1](https://arxiv.org/pdf/1801.08590v2#page=2), also [IEEE Transactions on Information Theory](https://doi.org/10.1109/TIT.2018.2873136), on a disguised item in nonadaptive group testing. We give the product inequality directly. To obstruct computation of one fixed bit, the disguised positions must affect that bit. Here many passing positions must land on private points in the same relabelled experiment. Larger thresholds require the separate pair and list argument.
* [Tran, McMorrow and Scarlett v1, 16 July 2026, Theorem 1](https://arxiv.org/pdf/2607.14448v1#page=3) permits thresholds chosen separately, with a counting bound for identification of a random set of given size. [Van der Hofstad, Müller and Riddlesden v3, 7 October 2026, §1](https://arxiv.org/pdf/2606.11353v3#page=3) and [Coja-Oghlan et al. v2, 3 August 2026, Theorem 1.1](https://arxiv.org/pdf/2606.27127v2#page=3) study sparse recovery and specific design models. None of these counting or recovery criteria gives (3) for one fixed output. The [cover-free family definition of D’yachkov et al. v1, 29 January 2014](https://arxiv.org/pdf/1401.7485v1#page=3) concerns arbitrary prescribed sets of columns. In (19) only the fixed list of pivotal contexts must have the stated small intersections. These preprints are comparisons, without an assumption of independent review.
* The [prior direct classification](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/result.md#which-full-support-words-are-excluded) did not cover arbitrary overlapping subset thresholds. Its [affine control](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/boundary.md) reduced at the answer to one cheap positive signal. Here the sparsity of the winning witness and the limited number of hits of its **original** row are used for different estimates. The [later single-observer extraction](https://github.com/amcnamara/research-complexity/blob/09f0974dc32805148f897fe8172288dd7338ff2d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/one-observer.md) gives another test for unrestricted words. Our estimate does not show that an individual observer passes that test with vanishing probability on its unconditioned samples.

On 26 December 2026 the program and semantic index searches included overlapping subset thresholds, affine plane majorities, polynomial image private positions, monotone compression and threshold group testing. Some local, artifact and DOI vectors were stale. The academic graph used the S2AG CS v2 snapshot of 10 November 2026, July 2026 Crossref links, arXiv release 316 and updates through 25 December. We checked references and citations for Aldridge and Cavalar et al. under both identifiers, and the listed group-testing preprints. The CS graph returned 42 citations and no references for Aldridge, 24 each for Cavalar et al., and 34 references with no citations for selectable thresholds. It did not resolve the Kardeş preprint by its arXiv identifier or [the JCSS paper on subquadratic threshold testing](https://doi.org/10.1016/j.jcss.2020.02.002) by that DOI. The CS subset limits citing years to 2020 onward and abstracts to 2018 onward. Older mathematics and recent editions have incomplete coverage. Priority is open.
