# Dense affine reduction costs

**Candidate handback for the gadget obligation.** The common-subspace implication holds. For unrestricted differences I obtain an equivalent graph inequality, a sharp order for typical prescribed cubic hosts and necessary conditions for any large saving. Whether the graph inequality holds in the worst case is unresolved. These are structural results about reductions. Independent review and priority remain open.

## Model and the intermediate question

In the [full model](subspace.md), the source is connected simple cubic with $n$ edges, edge expansion at least $`\rho\gt0`$ and public charges of odd sum. The simple cubic host $H$ has $N$ edges, girth $g$ and its own public odd charges. The address count changes from $`M\ge3`$ to two. Alice sees a legal row of $`n\lceil\log_2 M\rceil`$ bits and produces $N$ selectors. Bob sees all $`nM`$ independent table cells and produces two affine bits per host edge. Local computation is free. The separate deterministic maps and one fixed decoder must work on every input pair at **every** defective host vertex.

Let $`\Delta_h`$ be the difference of the two linear parts on edge $h$. If each difference is a sum of at most $`2k`$ cells and a member of any fixed space of dimension $r$, then for $`k\ge1`$

```math
rk\le \rho n/432\quad\Longrightarrow\quad N=\Omega_\rho(ng/k).
```

[The direct argument](subspace.md#local-calculation) uses the supervisor's proposal to take a basis of **realized local changes** of the dense part. Using single-address changes gives support at most $`6k+3`$ per basis vector. Freezing on the complement of their union keeps the original defects, including constants and odd active fibers. This allows the [path argument at 170abf95f](https://github.com/amcnamara/research-complexity/blob/170abf95fa77b2c3801b32300815177af42f5ed6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-affine/proof.md) after expansion pruning. This is a bound on physical edges even when the two slots have large common support. The division by $k$ is meant for positive sparsity budgets. A zero residual can be tested with $`k=1`$, or with the unrestricted results below.

The strongest version here is [the growing alphabet estimate](tails.md#table-proof),

```math
rk\le \rho n(M-2)/432
\quad\Longrightarrow\quad
N=\Omega_\rho\left(\frac{ng\log_2 M}{\log_2(2+(k/M)\log_2 M)}\right).
```

It even permits exceptional host edges with unrestricted differences if their joint selector pattern has sufficiently few values, as quantified in [the statement](tails.md). This uses [column substitution](distance.md), [disjoint support accounting](reuse.md) and the [path test on many letters](alphabet.md#a-uniform-path-test-on-many-letters).

## What would settle the dense case

For any finite simple graph $H$, let $`R(H)`$ be the largest matching size minus binary biadjacency rank over **bipartite multigraph minors**. Count multiplicities modulo two for rank and actual edges for matching. Let $`f(H)`$ be its fractional edge-disjoint cycle packing number. Every allowed reduction satisfies

```math
N\ge 2nM^3/7,\qquad
n\log_2 M=O_\rho(R(H)+f(H)),\qquad f(H)\le N/g. \qquad (1)
```

The first bound is a [direct active triple count](alphabet.md#a-count-of-active-triples). For the second, the [marked projection proof](proof.md) charges lost dimensions on disjoint discarded sets, removing the logarithmic loss in [the first sampling proof](converse.md). [Forbidding letters](alphabet.md#forbid-one-letter-at-a-time) gives the row length. [Subdividing by fractional lengths](edits.md#subdivision-with-nonuniform-lengths) gives (1).

The following universal bounds stand or fall together.

1. $`N=\Omega_\rho(ng)`$ in the unrestricted model. Testing only $`M=3`$ and an expansion bound allowing arbitrarily large cubic sources already suffices.
2. $`R(H)=O(f(H))`$ for every finite simple graph.
3. $`\nu(J)-\mathrm{rank}_2 A_J=O(m/g)`$ on every simple bipartite graph $J$ of maximum degree three with $m$ edges and girth at least $g$. Here $`A_J`$ is its biadjacency matrix and $`\nu`$ its matching number.

The two graph bounds have [the same optimal constant](packing.md#the-exact-fractional-comparison). Failure of the subcubic bound supplies conserving binary products with many independently prescribable marks. [Opening the marks](networks.md#opening-the-marked-edges) and [completing the host](expansion.md) would give $`N=o(ng)`$ at **every fixed** $`M\ge3`$, even on chosen hosts of exact prescribed girth and positive expansion. The output rule uses no guesses or communication. In the other direction the fractional packing bound together with equation (1) would give $`N=\Omega_\rho(ng\log_2 M)`$.

Useful tests for the remaining implication are [odd counts of perfect matching extensions](parity.md), [bounded directed degree with high undirected girth](graphs.md) and [the kernel pairing in two-sheet covers](covers.md). Testing just one matrix in a random cover leaves the extremum over subgraphs uncontrolled. The periodic example doubles its deficit and increases girth once. Neither it nor the [four-letter family](graphs.md#a-family-on-strings-over-four-letters) proves an unbounded ratio. The open step is to bound the supremum or exhibit a family with diverging ratio.

## Quantitative restrictions without the graph conjecture

* Write $`U=ng\log_2 M/N`$. For large $U$, [the joint column test](tails.md) finds more than $`\rho n(M-2)/32`$ cells such that **every** nonempty sum of their original difference columns has weight above $`g2^{c_\rho U}`$ even after arbitrary within-class corrections from [the specified subspace](distance.md). The set can depend on the partition. A constant fraction of uniform single-address edits must also flip more than this many actual selectors by [random halving](tails.md#repeated-halving-for-selector-changes). This strengthens [the ternary argument](changes.md) and complements the [potential dependence bound at b7347e987](https://github.com/amcnamara/research-complexity/blob/b7347e987b0d03737fdbbf5af34bd0b29707738a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-girth/forest.md#the-baseline-and-an-expansion-bound).
* On a uniform simple labeled cubic host, simultaneous representation of any expanding source with $`n\log_2 M\ge T`$ has probability at most $`2^{-c_\rho T\log_2 N}`$ once $`T\ge C_\rho N/\log_2 N`$. This includes the [specified girth and expansion conditions](probability.md). The proof counts [all minors](minor.md) and [short-cycle deletions](probability.md#short-cycles-without-a-disjointness-loss). For fixed $M$ and each specified source in $`a_\rho N/\log_2 N\le n\le b_M N/g`$, even literal maps attain probability $`2^{-\Theta_{\rho,M}(n\log_2 N)}`$.
* The [edge replacement bound](edits.md) permits redesigning the entire map. With exponentially small exception, after any $k$ replacements on the sampled host one still has $`n\log_2 M=O_\rho(N/\log N+k)`$. At fixed alphabet and girth, in the stated range above the usual threshold, order $n$ replacements suffice on expanding hosts and retain a positive expansion constant.

## What transfers to rectangle DAGs

Take preimages of each host rectangle under the two separate maps, composing every sink with the fixed decoder. This preserves full legal inputs, arbitrary overlapping binary covers including enlargement, and correctness throughout each sink. Each physical node including a sink is used at most once. Thus the source minimum is at most the host minimum. Sending the row and then an answer bounds the source minimum by $`2^{O(n\log M)}`$. In particular (1) limits the logarithm of any lower bound imported by this comparison to $`O_\rho(R(H)+f(H))`$. Typically the ceiling is $`O_\rho(N/\log N)`$ even for growing alphabets. None of these statements gives an upper bound on the host minimum.

For a conditional lower benchmark use the [degree comparison at 6b5e21f7](https://github.com/amcnamara/research-complexity/blob/6b5e21f7b80b54b636632b5aa284497023334d20/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/degree.md#a-source-at-the-required-degree) and the [external release at 1c9f5388](https://github.com/shmcg/lifting/tree/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof). The rational polynomial calculus premise concerns the **original cubic Tseitin vertex relation**. With $`t=2n/3`$ vertices and minimum middle cut $b$ on shores of size between $`t/3`$ and $`2t/3`$, put $`d=\lceil b/3\rceil`$. Expansion gives $`b\ge\rho t/3`$ and $`b\gt3(d-1)`$. Then [tseitin_pc_connected](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83) gives degree at least $d$. No degree premise is taken on the four-occurrence variant. The affine size bounds above require neither degree nor a lifting theorem.

At $`M_0=2^{32784}`$ the external [all-degrees inequality](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L23-L30) gives $`\log_2 S\gt d/256-2`$ for source rectangle size $S$. Also [the tradeoff](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PCTradeoff.lean#L58-L91) gives $`S\gt2^{ad}`$ at some $`q\le2^{Ca}`$ chosen for each positive integer $a$. Restricting to the first $q$ letters permits larger alphabets. This supplies no such conclusion for every smaller alphabet. The release is an external premise, without a local rebuild here.

At fixed $`M\ge M_0`$ the [startup routing map](https://github.com/amcnamara/research-complexity/blob/5818c8aaf823d0ac52c7f7093bc221a891c0adf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/2026-12-27-032445-startup.md), [Chuzhoy and Nimavat, Theorem 1.1, v2](https://arxiv.org/pdf/1901.09349v2#page=3) and the [explicit cubic family at bc2b95e71](https://github.com/amcnamara/research-complexity/blob/bc2b95e7119189ad007626894671eda163fd2f95/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-literal/sharp.md#sources-meeting-all-the-graph-hypotheses) yield the conditional exponent $`\Omega(N/\log N)`$ on prescribed cubic expanders at range two, as detailed in [the attainment argument](hosts.md#what-the-threshold-measures). Our typical ceiling therefore has the right order for this transfer on typical expanding hosts. On chosen hosts, a family violating the binary graph bound could instead beat the girth loss, conditional on the same external degree and lifting inputs for the rectangle consequence.

## Comparison with other work

* The earlier [clause count at c526cdd30](https://github.com/amcnamara/research-complexity/blob/c526cdd30b22cc79a0b7b541b6606d36d121f0f9/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-gadget/flags.md) already implies the cubic order in $M$ for fixed occurrences. The new role of the triple calculation is its direct affine constant and the control of the alphabet in the walk argument.
* [Braverman and He, local checks and equation (1)](https://arxiv.org/pdf/2610.10108#page=7) give the closest construction by opening independent coordinates. Their degree-ten verification over nine elements allows global certificates. [The comparison with the scalar tensor construction](networks.md#comparison-and-checks) explains why session distance alone in [Zhang et al., Lemma VI.1 and Proposition VI.2](https://arxiv.org/pdf/2610.09367#page=12) does not guarantee large girth including the marked edges. Here the maps are binary, separate and exact.
* [Mészáros, Question 1.3](https://www.etd.ceu.edu/2021/meszaros_andras.pdf#page=11), also stated in [Yoshida, Section 10](https://hexagonmath.org/pdf/2611.01037v1#page=14), asks about regular graphs of growing girth. A universal bound in the list would give binary adjacency nullity $`O(dv/g)`$ at degree $d$ and order $v$ by [the double cover and splitting argument](networks.md#consequence-for-regular-graphs). Yoshida's different ranks at equal local limits do not give this girth regime.
* [Huang, Theorem 1.1](https://arxiv.org/pdf/1806.01382#page=3) concerns the full random regular matrix. [The histogram count](minor.md#a-count-for-a-randomly-paired-matrix-with-a-known-matching) uses many simultaneous words and allows a choice of minor after exposure. [Friggstad and Salavatipour, Theorem 1.1](https://webdocs.cs.ualberta.ca/~mreza/research/EDC6.pdf#page=2) concerns integral versus fractional cycle packing. The needed comparison involves binary rank versus fractional packing.

The shared program and academic indexes and semantic paper search covered sparse plus low rank, undirected multiple unicast, rank and girth, guessing games, lifts, parity of perfect matchings, matrix signings and cycle packing. Citation and reference probes included `arxiv:2610.09367`, `arxiv:2610.10108`, `arxiv:1010.2619`, `doi:10.1109/tit.2011.2155618`, `arxiv:2008.08564`, `arxiv:2508.07030`, `doi:10.1109/tit.2025.3625539`, `arxiv:1806.01382`, `arxiv:1807.06465`, `doi:10.1215/00127094-2021-0006`, `arxiv:1901.09349`, `doi:10.1016/j.disopt.2020.100582` and `doi:10.1007/s00453-009-9349-5`. The S2AG CS v2 snapshot of 2026-11-10 has limited CS-to-CS edges from 2020 onward and abstracts from 2018. The arXiv metadata extends through 2026-12-25, with Crossref to arXiv from 2026-07 and selected updates. One broad search hit a temporary storage limit and was narrowed to titles and specific terms. Preprint and journal matching, references, later versions and coverage outside these sources are incomplete. The linked primary statements are the comparisons used. No priority claim follows from the searches.

## Replay and verification boundary

From the repository root the following checks passed with Python 3.14 and Lean 4.19. The largest graph example has 65,536 vertices per side, girth 14 and binary deficit 8,484.

```sh
(
set -eo pipefail
cd programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense
python3 --version
for f in networks rounds covers parity halving minors paths; do echo $f; python3 -B "$f.py"; done
python3 -B -u graphs.py --large
)
(
set -eo pipefail
work="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for f in Active Changes Distance Entropy Histogram Loss Matching Pivot Recovery Rounds
do
  echo "$f"
  lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/$f.lean"
done
)
node graph/github_math.cjs programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense/*.md
node --test graph/test_markdown_math.cjs
```

All 31 printed results in the ten local Lean files use only `propext`, `Classical.choice` and `Quot.sound` or a subset. The [formal interfaces](formal.md), [round checks](rounds.md), [entropy check](entropy.md), [recovery proof](probability.md#recovery-and-finite-check) and individual proof notes identify their hypotheses. The Python examples test finite identities and counterexamples to shortcuts. The expander walk, extraction and opening of networks, composition of the restrictions, random graph and edit arguments, and the equivalence as a whole are hand proofs. None of the replays constitutes independent review.
