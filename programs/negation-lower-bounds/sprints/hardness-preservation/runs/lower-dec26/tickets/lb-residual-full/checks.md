# Verification record and closest comparisons

## Replay

Use the repository root. The compiled interface for the [pinned line theorem](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/Line.lean) goes into a temporary directory. Lean 4.19.0 is selected by the checkout.

```sh
set -e
git diff --exit-code 1167e4436ba37a1a27d7ac304337ff5c72258843 -- programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/Line.lean
d=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full
python3 -B "$d/audit.py"
python3 -B "$d/gatecheck.py"
prev=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local
(
  cd lean
  "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$d/Pivot.lean"
  python3 -B - "../$prev" "../$d" <<'PY'
import os
import subprocess
import sys
import tempfile
from pathlib import Path
prev, current = map(Path, sys.argv[1:])
lean = [str(Path.home() / ".elan/bin/lean"), "-t0", "-DwarningAsError=true"]
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run([*lean, f"--root={prev.resolve()}", "-o", tmp + "/Line.olean",
                    str((prev / "Line.lean").resolve())], check=True)
    subprocess.run([*lean, str(current / "Order.lean")],
                   env=dict(os.environ, LEAN_PATH=tmp), check=True)
PY
)
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

## Formal coverage

* [Pivot.lean](Pivot.lean) treats charges as integer counts over a nonempty list of chains. `capacity` proves at most one change of each increasing output along a chain. `many` bounds the number of positions with charge below the number of chains. `no_change` finds a single context hiding a chosen low-charge bit simultaneously from the whole vector. `mask` gives pins excluding that bit on at most $`Kr`$ positions if each output reads at most $r$ bits and every essential incidence is pivotal on at least fraction $`1/K`$ of the list. The uniform permutation calculation supplying $`K=r!`$ is in [the hand proof](patterns.md#counting-pivotal-steps-under-pins).
* [Order.lean](Order.lean) imports the finite Hales–Jewett proof in the previous result. The hypothesis `ordered` allows the designated answer to increase when one full row is replaced by its letter. `batch` proves the implication for a set of rows. `simultaneous` produces the same pair for every answer, and `impossible` excludes any decoder increasing in those answers. The previously [checked score induction](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/Extract.lean) uses the leaf inequalities alone and so applies to positive data.
* The seven new `#print axioms` commands and the three in `Line.lean` each reported only `propext`, `Classical.choice` and `Quot.sound`. The ordered embedding, probability estimates, quadrature, positive circuit approximation, gate count and actual K3 instantiation remain hand arguments. This is a candidate result, without independent verification.

## Finite checks and failed shortcuts

[The word checks](audit.py) use the exact polynomial image predicate at small test parameters. These are logical controls, outside the asymptotic parameter schedule.

* At $`m=11,k=4,c=2`$, all 55 distinct nonconstant progression supports are minimal winners, and there are 22 maximal losers. The two actual high words have two fixed ones each. One merges two pairs by OR, the other two shifted pairs by AND. Seven positions of each are singleton wires. On all 2,048 words, both answers depend essentially on all 11 inputs. Relative to the seed the OR version gives 528 false positives and seven false negatives, the AND version 322 and 81. Both answers are ordered in the required direction on 1,144 of the 1,210 extreme pairs. Merely choosing any such pair would be insufficient.
* On the same field, the [sorted word](boundary.md#sorted-counts) registers every single addition below weight nine. Its leaf answer is threshold five. Every minimal winner fails it and every maximal loser passes it.
* At $`m=65537,k=6,c=3`$, the code enumerates all qualifying supports in a fixed 30-position set by extending each initial triple of values with constant second differences. The only supports are four planted rows. There are two letters, each having a chosen position in each row and two reserved partners ordered in opposite directions. The two supplied words use three fixed ones, four singletons, OR gates sharing a pin and thresholds of the two sums with weights $`i+1`$ and $`m-i`$. Unused slots are zero. The tests check the actual seed on the supplied sets. Both sums increase at all 216 single-row replacements. The first threshold choice gave only equalities in the designated answer. With the second choice 21 single steps strictly increased it. Among all 65 binary lines, 50 then had a common endpoint color, and in 20 of those the winning vector was strictly below the losing vector. Equality at the answer level cannot be imposed at every such line.
* [The gate check](gatecheck.py) independently tests (20) by whole truth tables, without implementing the counting proof. Four inputs, up to three binary AND or OR gates, repeated operands, and all subsets of one to three distinct output ports using every gate give 167,834 circuit and port choices. Of these 50,200 have an internal gate also supplied directly. For the 5,588 distinct sets of truth tables the code checks all 81 partial assignments. It counts which free directions can be hidden with zero or one further pin. All bounds passed, including 44,768 positive bounds indexed by circuit, port choice and number of pins.

## Sources and comparison

* Use the [Kardeş preprint v1, §3, equation (3)](https://arxiv.org/pdf/2612.00464v1#page=6) and [Theorem 3.2, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7) for the seed and family. The [pinned projection result](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/result.md) needed each high answer to ignore a fixed set of order $k$ source bits. Our tests first find positions that are hidden only in particular contexts, then allow budgeted extra signals and replacements. The [earlier overlap](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/overlap.md), [row extraction](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/rows.md) and [background argument](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/controls.md#preserving-long-private-sets-over-a-background) are internal candidate dependencies, with their original verification status.
* The pivotal charge is the [Shapley–Shubik index, 1954](https://doi.org/10.2307/1951053). The integration formula is the multilinear extension method of [Owen, 1972](https://doi.org/10.1287/mnsc.18.5.64). Gauss–Legendre quadrature for Shapley integrals already occurs in [QuadraSHAP v4, p. 30](https://arxiv.org/pdf/2605.05870v4#page=30) and [Quadrature-TreeSHAP v1, Theorem 2](https://arxiv.org/pdf/2605.04497v1#page=7). Here one rule is intentionally exact only for bounded arity. Its **uniform underestimation** on the two families of longer groups gives (8)–(9) by [the classical remainder formula](https://dlmf.nist.gov/3.5#E19). Replacement under a single order is related to [desirability in simple games](https://doi.org/10.1016/0165-4896%2885%2990032-0). We require joint replacements on a single embedded row system.
* [Aldridge v2, Theorem 1 and Lemma 4](https://arxiv.org/pdf/1801.08590v2#page=2), also [IEEE Transactions on Information Theory](https://doi.org/10.1109/TIT.2018.2873136), treats a disguised item in OR group testing and error for recovering a random defective set. [Tran, McMorrow and Scarlett v1, Theorem 1](https://arxiv.org/pdf/2607.14448v1#page=3) considers counting in a selectable threshold model. Whole-set recovery is stronger than computing one Boolean answer. The present argument needs the hidden positions to disrupt witnesses of a specified seed, simultaneously for a fixed family of shorter words, including mixtures of AND, OR and arbitrary bounded-support functions.
* The combinatorial line step uses [Hales and Jewett](https://www.jstor.org/stable/1993764) and the partition comparison in [Shraibman v2, Theorems 2 and 4](https://arxiv.org/pdf/1706.02277v2#page=4). Here the two sides can be ordered by different replacements for each letter. The positive test estimate uses [Cavalar, Kumar and Rossman v2, Lemmas 2.10–2.18](https://arxiv.org/pdf/2012.03883v2#page=7), the [journal version](https://doi.org/10.1007/s00453-022-01000-3), and the [pinned density proof](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/density.md#an-estimate-with-a-multiplicative-constant) and [sampling calculation](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/essential.md#separation-estimate), the latter using [Nunley, Hexagon v1, §3](https://hexagonmath.org/pdf/2612.04373v1#page=6). The second output closure is used specifically to handle a shrinking density and a growing control count.

Program and public semantic searches on 26 December 2026 included positive circuit compression, oracle wire cost, group testing, threshold tests and Harnik–Raz approximation. Some artifact and DOI vectors were stale. The academic index used the S2AG CS v2 snapshot of 10 November 2026, July 2026 Crossref to arXiv links, arXiv 316 and updates through 25 December. Reference and citation traversals checked Shapley–Shubik, Aldridge under both identifiers, strong separability (arXiv 2110.07381), selectable thresholds and both quadrature preprints. The CS graph returned 210 citations for the pivotal index and 42 for Aldridge, with no outgoing references for either. It did not resolve the Owen and desirability DOIs. Abstract coverage begins in 2018 and citing years in 2020 in this subset. The [earlier source comparison](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/checks.md#prior-comparisons-and-limits-of-the-search) records the seed and communication citation gaps. The listed preprint versions are comparisons, with no independent review assumed. Coverage of older mathematics and recent results is incomplete. Priority remains open.
