# Equal row supports characterize the fixed-channel guarantee

**Confirmed for the frozen statement.** I reviewed [cr-support at 521eea0a7](https://github.com/amcnamara/research-complexity/blob/521eea0a7bc5b6594c3600dd7203a0cc0e744c13/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-support/result.md) including [proof (1) with exponent eight](https://github.com/amcnamara/research-complexity/blob/521eea0a7bc5b6594c3600dd7203a0cc0e744c13/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-support/proof.md#statement), for the [robust obligation](../../../../../../OBLIGATIONS.md). I found no failed premise in this application. The stronger exponent, claims on classical mixtures and varying channels are outside this verdict.

Fix a finite stochastic matrix $K$ used independently on the classical outputs of a fixed finite-dimensional quantum instrument started in an invariant state. For each fixed $`0\lt\eta\lt1`$ the following are equivalent.

1. All input rows have identical support.
2. Every such source admits, for each fixed $`0\lt\delta\lt1`$, a single real chronological scalar amplitude per length $N$ of polylogarithmic width at whole-word TV at most $`\delta`$.
3. The universal guarantee holds with at most $`\exp(N^{1-\eta})`$ complex scalar terms, each on its own tree of maximum degree three and polylogarithmic maximum edge dimension.

Use one observation at each site or labelled leaf, no internal discarded indices and one positive global normalization of the sum of squared moduli. Each term's tree, order, entries, precision and phases may vary by length and law before observing the word. TV is half the whole-word probability one-norm. Polylogarithmic bounds may depend on source, channel and fixed parameters.

For each input alphabet size $`q\ge2`$, **one stationary real instrument**, chosen before $K$, of dimension at most $`216[1+64(12(q-1)-1)]`$ witnesses the converse. For every fixed channel with unequal row supports, any allowed list of $M$ terms of maximum width $W$ at error at most $`\delta`$ satisfies

```math
\ln M\ \ge\ cN\exp\big(-C[\ln(2W)]^8\big)-C+2\ln(1-\delta)
```

for all $`N,W\ge1`$ and $`0\le\delta\lt1`$, with positive constants depending only on the channel and alphabet. At fixed width the number of terms is exponential in length for each fixed error below one. Even at polylogarithmic width the right side eventually exceeds $`N^{1-\eta}`$. When $q=1$ the observed law is a product.

## Independent checks and scope

* [Common support](upper.md). The stored-bit example defeats a likelihood comparison across all histories. A direct decomposition into recurrent components and cyclic phases gives a comparison inside each phase. Dyadic cells for their posterior weights control the rank of an approximant to the full probability root. Applying prefix projections from longest to shortest keeps the ranks on the same real scalar amplitude. This independently checks the positive direction without a hidden Markov realization assumption.
* [Unequal supports](lower.md). In the one-sided channel a single exclusive letter suffices for a pair of inputs in opposite orders to certify two specific words. Restricting a proposal to their union could increase rank exponentially. The calculation instead tests free physical outputs across edges separating many adjacent sites and uses a coloring of whole slot hulls otherwise. It accounts for each clock phase, every failure word and arbitrary reweighting of the success count by the proposal. The finite-label normalization works even when many labels prescribe the same word.
* **Imported results.** I used the [finite rotation test](https://github.com/amcnamara/research-complexity/blob/f9904e97f290568778e0a223f9b663f66b8be43f/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-segments/rotation.md) and [independent-block implication](https://github.com/amcnamara/research-complexity/blob/b3668b1cb35d9da71248c3bd95af031a2cac651c/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-width/amplification.md), previously reviewed in [cr-segments](https://github.com/amcnamara/research-complexity/blob/f950be49308e9ba53338284c8172c77ea4c7e85d/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-segments/review.md) and [cr-amplify](https://github.com/amcnamara/research-complexity/blob/cb0cde52ac49f258a5e3d82db2fc85009f388d48/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-amplify/review.md). Here I checked the exact rank, dimension, grid, error, independence and topology hypotheses of those implications. This application does not depend on the later pointwise lemma.
* **Exposure.** This is a continuing CHECK reviewer. I previously checked both imported arguments and saw program materials, searches and other ticket results. I froze the one-sided, phase, tree and normalization tests and that prior exposure before opening the evidence for this assignment. I cannot exclude incidental earlier exposure. The seven hashes in the designated pin matched the published main files at review.

## Verification

[Grid.lean](Grid.lean) proves the singleton affinity estimate, the weighted rare-event estimate, and positivity and TV control after normalizing arbitrary finite label tables, including noninjective encodings. The parent [Support.lean](https://github.com/amcnamara/research-complexity/blob/521eea0a7bc5b6594c3600dd7203a0cc0e744c13/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-support/Support.lean) covers certificate products and the grouped singular-value calculation from its stated identities. The six declarations passed at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. The instrument construction, spectral and geometric arguments, imported analytic result and asymptotic assembly remain hand proofs.

[Gate tests](gates.py) ran 39 exact slot scans at $D=72$ on all basis columns, including clipping. With four-bit dyadic rotations and reduced layer counts and depths, independent path sums matched the two-bank density calculations. Summing flags coherently failed all three instances. [Routing tests](routing.py) checked 64,368 edges and 1,660 joint cuts on 144 trees. The selection rejected 124 hulls for excess exits. These diagnostics do not reach the asymptotic rotation grid.

The parent replay covered 130 channels, 9,494 numerical singular-value tests, 32,894 adjacency splits, 192 exact frame maps and 1,344 conditional products. I also replayed the historical stationary and nonnegative-cut controls including 6,138 exact word probabilities. The following commands use Python 3.13, NumPy 2.3.4, Lean 4.19.0 and sibling mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Run from the project root.

```sh
set -eo pipefail
base=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets
d="$base/cr-observations"
parent="521eea0a7bc5b6594c3600dd7203a0cc0e744c13:$base/cr-support"
gate="925ef7dcfbc1ec4b4d7c686079157a6dccae9ed1:$base/cr-noise"
python3.13 -B -Werror "$d/gates.py"
python3.13 -B -Werror "$d/routing.py"
git show "$parent/channels.py" | OPENBLAS_NUM_THREADS=1 python3.13 -B -Werror -
python3.13 -B -Werror - "$parent" "$gate" <<'PY'
import subprocess, sys, types
def source(directory, name):
    data = subprocess.check_output(["git", "show", directory+"/"+name+".py"])
    return compile(data, name+".py", "exec")
for mod, pos in (("channels", 1), ("shells", 2)):
    module = sys.modules[mod] = types.ModuleType(mod)
    exec(source(sys.argv[pos], mod), module.__dict__)
exec(source(sys.argv[1], "trials"))
PY
h=metrics/information-dec20b
git show 49385012028e1b064ff4faa53e7d2ffecc52b561:$h/j20-check-stationary-noise.py | python3.13 -B -Werror -
git show e57e3ff8140217cbf5dd6c3bd9c2451c9abe0305:$h/j20-rank-born-upper.py | python3.13 -B -Werror -
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
file="$PWD/$d/Grid.lean"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
  git show "$parent/Support.lean" | ~/.elan/bin/lean --stdin --trust=0 -DwarningAsError=true
)
```

## Prior work and decision

The support criterion for positive zero-undetected-error capacity appears in [Bunte and Lapidoth, Remark 1](https://www.isiweb.ee.ethz.ch/papers/docu/buch-alap-2012-1.pdf#page=2) and [Bunte, Lapidoth and Samorodnitsky, Z-channel reduction](https://arxiv.org/pdf/1309.4930#page=3). The [historical support test](https://github.com/amcnamara/research-complexity/blob/bdf271d166644035a79f438b1b2d0e9e80e302a9/metrics/information-dec20b/j20-rank-channel-support.md) used run probabilities for exact homogeneous hidden Markov realization. The noisy model in [Fanizza, Lumbreras and Winter, v2, Theorem 6](https://arxiv.org/pdf/2209.11225v2#page=6) changes the instrument maps internally. These comparisons leave approximation on the unchanged physical output sites unresolved.

[Glasser et al., NeurIPS 2019, end of Section 4](https://proceedings.neurips.cc/paper_files/paper/2019/file/b86e8d03fe992d1b0e19656875ee557c-Paper.pdf#page=7) and [extended v2](https://arxiv.org/pdf/1907.03741v2#page=8) raise approximation after exact tensor rank comparisons. The result here decides a fixed observation criterion under whole-word TV with independent tree choices. [Li et al., Theorem 3.2](https://arxiv.org/pdf/2605.11471#page=4) address computational hardness for continuous targets under KL loss. [Sundar and Elliott, introduction](https://arxiv.org/pdf/2601.16126#page=1) allow alphabet augmentation for quantum sampling. Neither comparison supplies the stated structural bound.

I checked shared program and historical records, semantic search, academic titles, primary texts and available references and citations under the preprint and published identifiers. The local snapshots include S2AG CS from 10 November 2026, July 2026 Crossref links, selected OpenAlex updates from 23 December and arXiv changes through 25 December. Some reference lists were empty, including the indexed coding and Glasser records. The Glasser DOI returned its preprint record. No separate Allerton preprint was established. The cyclic decomposition reference had only partial Crossref coverage. Priority and correction coverage remain open.

**Recommendation.** Record the fixed-channel dichotomy under robust. The first barrier to using this proof uniformly along changing channels is the lack of fixed lower bounds for the positive likelihoods or, on the other side, the certificate probability and split gap. The result gives no efficient synthesis or general monotone circuit simulation claim.
