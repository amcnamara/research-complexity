# One bounded purification against independently chosen trees

**Confirmed for [cr-width, purification.md at 850215e34d5b103389e823bb9ff09d8edbd87c6b](https://github.com/amcnamara/research-complexity/blob/850215e34d5b103389e823bb9ff09d8edbd87c6b/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-width/purification.md).** This CHECK addresses [robust](../../../../../../OBLIGATIONS.md). I find no failed premise in the assigned claim. One generally nonstationary binary process works for every prefix and width.

For every $`N\ge1`$ its length-$`N`$ law is exactly

```math
 P_N(x)=\sum_a[A_1(x_1,a_1)\cdots A_N(x_N,a_N)]^2
```

with real chronological cores, scalar boundaries, fixed bond bound $`D=144(100001+1)+8`$ and fixed local flag bound $`F=2D`$. Cores may depend on position and horizon. Let $`M_\delta(N,W)`$ minimize the number of scalar complex amplitudes whose globally normalized sum of squared moduli has whole-word TV at most $\delta$ from $`P_N`$. TV is half the probability one-norm. Each term may have its own fixed tree of maximum degree three on the individually labelled bits, any order, edge dimensions at most $W$, arbitrary entries and precision, and no internal discards. For some absolute positive $c,C$, simultaneously for integer $`N,W\ge1`$ and $`0\le\delta\lt1`$,

```math
 cN\exp(-C[\ln(2W)]^6)-C+2\ln(1-\delta)
 \le\ln M_\delta(N,W)\le\ln M_0(N,W)
 \le CN\exp(-c[\ln(2W)]^{6/7}).
```

At any fixed tolerance below one, every fixed width requires exponentially many terms. Every width sequence tending to infinity permits a subexponential list even at zero error. A bounded subsequence of widths rules out that conclusion. The two estimates leave a substantial gap as functions of width.

## What was checked independently

1. [Terminal rotation test](rotation.md). I traced the historical analytic proof from the discrete normalizer through the two incompatible internal paths. Its only structural input after rescaling is a collection of simultaneous row span bounds with the output included. Restrictions preserve the actual row identities on every remaining label. A common center draw for all directions is essential to the final dimension contradiction.
2. [One rooted tree](tree.md). I counted hull intersections by subtracting edge counts from vertex counts, then deleted a selected slot and counted possible replacements at branch vertices. Each retained slot is a descendant region with at most one smaller region removed. [Segments.lean](Segments.lean) shows why individual ranks then control all nested segments of the same amplitude. Three equality pairs give a failure test for omitting the output. Both fixed-topology mean squared bounds survive optimization of entries after the visible controls.
3. [One process and two budgets](rates.md). A suffix Gram matrix supplies the last local flag. A separate deterministic readout gives the exact scalar prefix upper bound. Completed copies give the lower bound even under interleaving across blocks and unequal component weights. All started copies count for the upper bound. The two arguments use the same process, including at the smallest horizons and widths.

**Exposure and reuse.** Before the freeze I had seen the program and sprint and reviewed cr-late, cr-amplify and cr-timing in this session. The two sensing reviews have no mathematical role here. The direct dependency is [my earlier amplification review at cb0cde52a](https://github.com/amcnamara/research-complexity/blob/cb0cde52ac49f258a5e3d82db2fc85009f388d48/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-amplify/review.md). It checked [amplification (1) at b3668b1cb](https://github.com/amcnamara/research-complexity/blob/b3668b1cb35d9da71248c3bd95af031a2cac651c/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-width/amplification.md), unchanged in the current pin. I import its implication from the two control-averaged bounds to the mixture estimate, including the reveal order, terminal marginal and squared affinity accounting. It supplied neither of the input gaps for this source. The rotation and free-order records linked in [the analytic check](rotation.md) supply the historical method, and the prefix check linked in [the rates](rates.md) supplies the unfinished-block operation. I froze before opening this ticket's evidence. I cannot exclude earlier incidental exposure via program or index summaries. This is a separate application review by the same reviewer.

## Evidence and limits

[Independent tests](check.py) enumerate 10,395 trees on seven payload leaves plus output, including 96 disjoint selections failing the branch test. Another 6,750 grouped or scrambled masks on 27 payload leaves exercise fixed exterior sites and all subset cuts on passing masks. The output example has separate ranks four and joint rank eight. Exact integer and rational checks compare 127 Gram prefixes of a small signed law and 3,729 visible readouts against direct marginalization, including missing continuations. There are 126 schedule boundary tests at the actual scale lengths and six width threshold tests. The small law substitutes for the enormous rotation block only in the finite prefix diagnostics.

The pinned slot replay gave 198 branch failures, 495 passes and 9,702 intersections on a different seven-leaf test **including** its output, then 4,320 mask cases. The four historical Python controls, the previous amplification checks and the Lean declarations listed below also replayed. The new Lean results prove actual-row expansion and the joint dimension inequality over a field. At trust zero all axiom reports use only `propext`, `Classical.choice` and `Quot.sound` or subsets. The geometry, full analytic argument, probabilistic bounds and asymptotic assembly are hand proofs.

Replay from the repository root with Python 3.13, NumPy 2.3.4 for the earlier controls, Lean 4.19.0 and sibling mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
base=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets
d="$base/cr-segments"
s=850215e34d5b103389e823bb9ff09d8edbd87c6b:$base/cr-width
a=cb0cde52ac49f258a5e3d82db2fc85009f388d48:$base/cr-amplify
h=metrics/information-dec20b
r=a4489ee5042ca5b3663dfa14db6a0461db615451:$h/j20-rank-fixed-puri
c=49fb898233485da96026e5bcfed2776b8775a971:$h/j20-check-fixed-puri
u=af7a355fdb9df96b1768d8c888aeb153a3e94a9b:$h/j20-rank-free-order
v=7df678544604025dcfa2670b9ef3e3c380dc0e4d:$h/j20-check-free-order
python3.13 -B -Werror "$d/check.py"
for testfile in "$r.py" "$c.py" "$u.py" "$v.py" "$s/forest.py" "$a/check.py"
do
  git show "$testfile" | OPENBLAS_NUM_THREADS=1 python3.13 -B -
done
python3.13 -B - "$s" <<'PY'
import subprocess, sys, types
def source(name):
    data = subprocess.check_output(["git", "show", sys.argv[1] + "/" + name])
    return compile(data, name, "exec")
mod = sys.modules["forest"] = types.ModuleType("forest")
exec(source("forest.py"), mod.__dict__)
exec(source("slots.py"))
PY
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
file="$PWD/$d/Segments.lean"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
  for f in "$r.lean" "$c.lean" "$s/ForestCut.lean" "$a/Prefix.lean"
  do
    git show "$f" | ~/.elan/bin/lean --stdin --trust=0 -DwarningAsError=true
  done
)
```

## External scope and decision

[Glasser et al., NeurIPS 2019, Proposition 3 and Table 3](https://proceedings.neurips.cc/paper_files/paper/2019/file/b86e8d03fe992d1b0e19656875ee557c-Paper.pdf#page=6) give the exact-rank comparison. Their [extended version 2, end of Section 4](https://arxiv.org/pdf/1907.03741v2#page=8) poses the approximation question. The historical separation already treats a scalar train in a freely chosen order. The checked result here quantifies the cost even with independently redesigned branching trees and a global list. [Florido-Llinàs et al., version 2, Definition 1](https://arxiv.org/pdf/2410.19541v2#page=3), [journal record](https://doi.org/10.1103/8sbs-t24w), test approximation of a specified pure state across all permutations. Here the phases are free and a single successful list suffices. For the relation of tree ranks to flattenings compare [Ye and Lim, version 2, Lemma 8.7 and Theorem 8.8](https://arxiv.org/pdf/1801.02662v2#page=25).

I checked targeted web and primary texts, repository history and semantic search, and sampled citations and references under the Glasser and permutation identifiers, including the permutation DOI. Coverage includes S2AG CS from November 10, 2026, July Crossref links, selected December 23 OpenAlex records and arXiv metadata through December 25. Some vectors were stale. Some reference lists and the permutation DOI query returned no edges. Publication versions can differ. Priority remains open.

**Register recommendation.** Retain this as a verified separation under growing width and independent tree redesign. A distinct structural question is whether the same obstruction survives a single time-independent source instrument. This verdict covers only the pinned nonstationary construction. It makes no finding on later stationary work, efficient compilation or the monotone circuit question.
