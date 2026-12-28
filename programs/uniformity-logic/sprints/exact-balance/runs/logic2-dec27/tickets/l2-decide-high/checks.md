# A cap on high labels alone

DECIDE · [Decision register](../../../../../../OBLIGATIONS.md) · [Parent](https://github.com/amcnamara/research-complexity/blob/bdd0f2a53656e2d05b60633e8f51191773af5458/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-middle/scope.md#how-much-of-the-middle-has-to-be-sparse) · candidate for independent review

## Receiving decision

**The existing reports lose a promised bit even with at most one high label and no erroneous positions.** In fact a fixed background on $`O(N^{3/5}\log N)`$ positions makes one clean response array legal regardless of every other source population. Two fixed deterministic short sources can realize opposite decisions. With direct access to a printed source, an arbitrary readout could simply decide these examples by their length rule. The stronger consequence there is an implication between algorithms.

| Question | Answer and scope |
|---|---|
| What does a single high cost for hidden populations? | [Mask argument (1)–(6)](masks.md). At the actual seed size, deleting one word per nonempty label can leave all the midpoint replies legal. With only the reports, every subset must be decodable. Even if the input can select among $Q$ layouts with corresponding decoders, $`N+1\le Q(1+\lfloor mW/(2E+1)\rfloor)`$. A block-wide layout has $`Q=1`$. The chain capacity is attained for known edit budget. |
| Can one use that chain directly for short descriptions? | No. It takes more inputs than there are printed sources. [The separate literal construction (7)–(15)](shield.md) protects two slopes and repairs their exceptional pools. It defeats the exact questions of the parent, including the near-high variant. |
| Could a decoder inspect the source too? | [Reduction (16)–(20)](direct.md). If such a readout succeeds on every legal array, the same task at every smaller source width can be done without the array, with the same deadline exponent and common $`2^{O(N)}`$ time. The high cap is preserved. Quantifying over all strictly subcritical widths gives equivalence. At the exact width (20) allows a time loss. Each additional premise used to obtain the readout remains a premise. |
| Do other questions face the same obstruction? | [Address comparison (21)–(24)](addresses.md). A short cover of every qualifying source's highs even exists jointly. With fast entry computation, repeating individual labels works under the simultaneous premise. The first $`2^{\lceil3n/5\rceil}`$ unprotected positions give a concrete dense-background subclass. A deterministic sorted lookup in $`o(N^{9/8}/n)`$ on the full problem fails by self-application. This leaves the slower pooled deadline open. |

The original prediction at `dc168825a` concerned the adjacent chain and the shortage of literal programs. The permanent set and the reduction using directly translated rows arose after the chain test. The corrected proof of the endpoint compiler is at [this revision](https://github.com/amcnamara/research-complexity/blob/0e52ff3b0d4c7fca2e8acfef8024224f0f601458/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-high/direct.md#the-boundary-of-the-reduction). An earlier draft duplicated part of that paragraph. The final replay uses the corrected text.

## Why this leaves the decision obligation open

Use the [CLOCK image](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#transfer-to-one-graph-size) with its own [scope of review](https://github.com/amcnamara/research-complexity/blob/71dfafd4de829a96d902fc59f9016a7254531b32/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md). The graph question is existence at **one** given positive size of a simple undirected graph of maximum degree three with half the singleton markings successful for the fixed sentence. At the compiler's fixed positive integer constants $c,d$, its candidate sizes are

```math
 X(j)=2c(2j+4+(j+2)^d)^2,\qquad j\ge1 .
 \qquad (25)
```

The prescribed word is part of the decoded input after removing the leading one of $j$ and parsing the frames. A low fraction can contain this word. A high fraction can omit it. Even recovering every promised label of a shell does not answer that membership question.

* For all sizes of the form $`2c(t+1)^2`$, $`t\ge0`$, test divisibility and whether the quotient is a positive square. Reject zero. Binary arithmetic after reading unary input gives a polynomial unary algorithm, with no witness to construct.
* For the two fixed deterministic sources of [the adverse example](shield.md#two-fixed-short-sources), invert (25) by binary search using strict increase. Reject other sizes and malformed frames. On the restricted inputs, compare the literal description and run the corresponding deterministic table until halt, failure or the decoded ceiling. The finite setup for small blocks can use terminating defaults. All its length calculations, the alternating comparison and the computation of the first unprotected label take polynomial time in the word length, even if the supplied ceiling is much larger. Counting actual steps against its binary representation costs polynomial time in the frame length. This directly decides the restricted timer instances. The two candidate inputs have different printed descriptions. Identical reply arrays do not identify their graph sizes.

The obstruction applies to representation by those reports and to the specified list generators. The unrestricted deterministic decision problem for the complete sentence, arbitrary high-only recovery under the simultaneous assumption, and removal of the numerical premise itself remain open.

## Prior evidence and attribution

* [Alon and Hod, Optimal Monotone Encodings, introduction and Theorem 3](https://web.math.princeton.edu/~nalon/PDFS/moncode11.pdf#page=1) study monotone injections on bounded-size subsets. [The prior exact chain argument](https://github.com/amcnamara/research-complexity/blob/a8dc7890e3ae043dc14ffbea661fef3810ab5882/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-census/limits.md#how-many-monotone-tables-must-a-transcript-distinguish) counts flips under separate table edits. [The common-position proof](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/positions.md#the-distance-that-the-promise-supplies) splits projected differences. Here the promised chain itself is nonmonotone and has only one high. A common midpoint completion on the auxiliary masks restores a monotone chain. The [SYNTH census](https://github.com/amcnamara/research-complexity/blob/a8dc7890e3ae043dc14ffbea661fef3810ab5882/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-census/clock.md#conditional-result) needs a cap on **all** fractions above one third and a growing joint witness. Its decreasing marker proof cannot use a cap only on the highs. The [supervisor's moving-table estimate](https://github.com/amcnamara/research-complexity/blob/d825d8a8ba7e94fe1e11e33d31761562fd35c94e/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/panel-gain.md) controls mean error and permits isolated mistakes.
* [Buhrman and de Wolf, Sections 4.1 and 4.2, Definitions 1 and 2](https://homepages.cwi.nl/~rdewolf/publ/other/tcs.pdf) give the standard certificate and sensitivity notions. Surviving a change outside a certificate is elementary. The count in (5) chooses simultaneous deletions across all cells, layouts and seeds for one population. A bound on changes of individual coordinates by itself does not ensure safety of a union of changes.
* [Guruswami, Umans and Vadhan, Theorem 3.3 and Remark 3.4](https://salil.seas.harvard.edu/sites/g/files/omnuum4266/files/salil/files/acm2009.pdf#page=10) supply the maps used by the [older pair construction](https://github.com/amcnamara/research-complexity/blob/caae6c9ee0b47149ca62e8b84e94abfc18f8e792/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-pairs/maps.md). The new adverse argument only needs their count, bucket range, computation cost and the separate affine-pool geometry. The earlier [single-threshold counterexample](https://github.com/amcnamara/research-complexity/blob/bdd0f2a53656e2d05b60633e8f51191773af5458/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-middle/cluster.md) calibrated a small background to an intermediate reply. Here many labels lie one rounding step below the high endpoint, and the construction forces a full eligible set on the protected part at every tested threshold.
* [Cheraghchi and Nakos, version 2, abstract and introduction](https://arxiv.org/abs/2006.08420v2) use list-disjunct measurements to recover small supersets of defectives. The additional resource in (22) is address generation inside a short program before receiving replies, when arbitrarily many other labels can have intermediate fractions. The [literal movement loader](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/loader.md) pays for the raw source and column. [The timer argument](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/gate.md#charging-every-unary-field) already identifies duplicate work columns. Cost (18) uses that observation and duplicate row removal to keep one translated row per old row at the original deadline exponent.
* [Moschovakis, extended abstract, Theorems 1 and 2](https://www.math.ucla.edu/~ynm/papers/ynmcsl2009.pdf) and [the published version](https://doi.org/10.2178/bsl/1286889124) describe Kleene's recursion theorem and literal self-reproduction. Compare [Terwijn's survey, version 1](https://arxiv.org/abs/2402.03069v1). The listing operation in the address test is an instance of standard self-application. The extra checks are that the high promise holds before the proposed procedure's termination is known and that subsequent execution fits the literal source clock.

I consulted the shared program and cumulative indexes and searched under monotone encoding, adjacent supports, common errors, certificate complexity, group testing, self-printing and the recursion theorem. Some local vectors were stale. The [offline academic index](../../../../../../../../graph/knowledge/README.md#coverage-and-attribution) had S2AG CS v2 dated 2026-11-10 with citing years from 2020 and abstracts from 2018, arXiv through 2026-12-25 and July 2026 Crossref links. I checked primary texts and sampled forward and backward records. The S2AG citing and reference counts for [the encoding paper](https://doi.org/10.1109/TIT.2008.2011507) were 1 and 0, for [the decision tree survey](https://doi.org/10.1016/S0304-3975%2801%2900144-X) 226 and 0, for [the group testing paper](https://doi.org/10.1109/FOCS46700.2020.00115) 31 and 96 under the shared preprint and proceedings identifier, and for the recursion article 10 and 0. These are incomplete records. In particular the search misses portions of older citations, alternative editions and newer results. No independent review or priority determination is claimed.

## Reproducible checks

Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors. All 24 new declarations and ten older declarations passed. All printed axiom lists contain `propext` and `Quot.sound`. The only additional axiom is `Classical.choice` where used.

| File | What is checked |
|---|---|
| [Continuity.lean](Continuity.lean) and [Menus.lean](Menus.lean) | Seven declarations covering use counts, union loss, midpoint legality, pullbacks given slot sizes, the mask inference, common edits and hint capacity. The position split imports [Distance.lean](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/Distance.lean). |
| [Shield.lean](Shield.lean) | Six declarations on slopes, the field calculation, partner substitution and preservation. |
| [Direct.lean](Direct.lean) | Five declarations on exact stopping, suffix replication, high-set cardinality, recovery and printed width given the two charges. The [older column count](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/Columns.lean) was replayed separately. |
| [Addresses.lean](Addresses.lean) | Six declarations on union size, rounded exponents, conditional recovery, the cap before halting, missing label and bisection. |

These checks do not formalize the CLOCK compiler, the time and size asymptotics, the self-printing source, the choice of actual populations or the independent verification of the graph image.

[Finite controls](controls.py) cover all 65,536 seeds of length $4N$ at $`N=4`$ with one uniform observation, all 168 monotone Boolean functions, and 13,608 mask and restoration comparisons. A nonuniform probe demanding the last word loses all 512 seeds on its deletion, compared with none for the selected light words. The script checks 4,096 pairs of error balls, 375,120 edited chain reports and 45,045 sorted lists. For scaled layouts on 256, 512 and 1,024 labels with 19, 29 and 37 field elements respectively, 85, 142 and 225 permanent labels sufficed. There were 4, 9 and 16 exceptional pools. The corresponding checks cover 34,884 residual Boolean comparisons plus all flags and names. These scaled maps deliberately include singletons. No finite example substitutes for the asymptotic proof.

[Clock controls](clocks.py) pin the bytes of the [original supplied-trace checker](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/controls.py). For 312 supplied histories the literal guarded rows, merged identical work columns and renumbered states and deduplicated rows agree with the originals through their deadlines. This includes 12 exactly on the last tick, 12 one late and 28 with an illegal last move inside the ceiling. Another 156 cases test time zero. The setup is unrolled for the fixtures. The script also checks 32,768 rounded deadlines, 512 alternating cutoffs, 2,000 packings, 65,536 values of (20), 196,608 easy-square tests, 4,608 exact timer inversions and 18,432 rejected neighbors.

Run from the checkout root with the shared Mathlib build.

```sh
set -eo pipefail
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-high
python3 -B "$here/controls.py"
python3 -B "$here/clocks.py"
python3 -B - <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory
import os, subprocess
here = Path("programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-high").resolve()
pin = "3b6ec94f00b16fc3c39725e16380c3006133f3b0:programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/Distance.lean"
colpin = "ddd15b13c4e46fdd42beb96066d3bc0491b0c94a:programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/Columns.lean"
lean = str(Path.home()/".elan/bin/lean")
libs = sorted((Path.home()/"Workspace/math/.lake/packages").glob("*/.lake/build/lib/lean"))
args = [lean, "--trust=0", "-DwarningAsError=true", "-j1"]
with TemporaryDirectory() as build:
    env = dict(os.environ, LEAN_PATH=os.pathsep.join([build, *map(str, libs)]))
    dist = Path(build)/"Distance.lean"
    dist.write_bytes(subprocess.check_output(["git", "show", pin]))
    subprocess.run([lean, "--version"], cwd="lean", check=True)
    subprocess.run([*args, "--root="+build, "-o", dist.with_suffix(".olean"), dist],
                   cwd="lean", env=env, check=True)
    col = Path(build)/"Columns.lean"
    col.write_bytes(subprocess.check_output(["git", "show", colpin]))
    subprocess.run([*args, "--root="+build, col], cwd="lean", env=env, check=True)
    for name in ["Continuity.lean","Menus.lean","Shield.lean","Direct.lean","Addresses.lean"]:
        subprocess.run([*args, here/name], cwd="lean", env=env, check=True)
PY
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```

**Next decision.** Seek an independent check of the two-slope preservation, the translated row budget and the time-limited self-application. A distinct positive test would be a single-valued way to certify a suitable cover entry within the pooled time budget of (22), without assuming short lists of near-high labels. Repeated access to the same old reports alone faces (16).
