# LOSS handback on the fixed-alphabet exponent

**Decision for the gadget obligation.** Whether every bounded-degree expander admits a linear exponent at two addresses or inner product on two bits per party remains open here. There is a decisive obstruction to importing it by the ordinary preimage inequality from **any connected bounded-degree full Index source at any larger fixed alphabet**, if each host Bob pair reads a bounded number of source tables and each host output has a bounded list. Both arbitrary separate maps and a direct small-gadget proof require further investigation.

## What changed

Let $N$ be host order, $g$ its girth and $`L=\min(g,\lfloor\log_2(N+1)\rfloor)`$. Require full Cartesian products, public charges of odd total, exact answers at every defective host vertex and deterministic separate input maps without communication. The list at a host vertex is fixed before either input. Alice can inspect her whole row. Neither location nor algebraic degree restricts Bob's functions in the first row below. A binary rectangle DAG can enlarge and overlap children and reuse a vertex arbitrarily often. Count sinks and all other physical vertices once.

| Finding | Precise limit |
|---|---|
| [All connected sources of bounded degree](separators.md) | With bounded host degree and bounded tables per pair, the **source** log minimum is $`O(N\log(2+L)/L)`$. The proof also permits larger supports under the explicit incidence and co-occurrence budgets there. |
| [Cubic expanding sources](crossing.md) | A forest test under edits of unselected cells gives a girth cost for **nonlinear** maps with either gadget, including IP on two bits per party. |
| [Full factor on subcubic hosts](projection.md) | For cubic expanding sources on $n$ edges and bounded tables per pair, $`N=\Omega(n\min(g,\log n))`$ for two addresses. For inner product the same proof needs bounded-radius supports. |
| [Full factor with repeated pairs](intervals.md) | For bounded-degree expanding sources on $t$ vertices, either gadget pays $`\Omega(t\min(g,\log t))`$ table incidences if only $O(t)$ distinct source pairs occur at host stars after the allowed deletion. Arbitrary host degree is permitted. |
| [Test of direct transport](direct.md) | Two width-two covers defeat the specified first-child finite-difference correction for every common selector when $`2D\lt n`$. The covers admit degree-two projected derivations. |

On hosts of girth $`\Theta(\log N)`$ the source ceiling in the first row is $`O(N\log\log N/\log N)`$. On the expanding sources and bounded-degree hosts of the full-factor cases with bounded tables per pair it is $`O(N/\log N)`$, splitting at source size $`\sqrt N`$. Thus changing source topology alone cannot give a linear import under the first row's hypotheses. There is no upper bound on the actual host minimum from these results.

For the sprint's two-address port convention the host port count is $`P=\sum_v 2^{d_v}`$, between $N$ and $`2^\Delta N`$ at degree bound $`\Delta`$, exactly $8N$ in the cubic case. No statement here transports a lower bound through a shared NOT. The small-gadget search lower bounds below are conditional historical controls. The new negative map statements do not assume polynomial calculus lifting.

## The fixed source, the public question and the conversion

The [December 24 question](https://opengoat.com/c/pnp/t/3100e2def1a84a373b68133b22b63686b9ea3fc79191038f1f65e294a3a13b11) asks for the $`2^{\Omega(N/\log N)}`$ scale on four-regular expanders with a small constant gadget. Here the two-address inputs use three total bits per edge, and inner product uses four total, split two and two. Larger inner products can realize that restriction by zero padding. This distinguishes the bit conventions without relying on a reading of the ambiguous example in the question.

In the [public discussion](https://opengoat.com/c/pnp/t/3100e2def1a84a373b68133b22b63686b9ea3fc79191038f1f65e294a3a13b11.json), ChihweiLHBird's first and second notes already give a subcubic routing construction, minor conversion by medians, path copying, charge correction and recovery of outputs. They start from comparisons of indexed local assignments at vertices, paying quadratic address cost with a growing alphabet. The final note also considers chosen hosts. I checked the seven-entry snapshot generated 2026-12-27 04:34:08 UTC, SHA-256 `2675b4ee28084a72d93aeb56d9e34d957dd85ebe09593394296b275a0b87d48f`. Compare [the earlier attribution](https://github.com/amcnamara/research-complexity/blob/412e90d8004438097c85b921a4df031c72dffaf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/comparison.md#two-addresses--what-changes-in-the-source). Snapshot dates and listing status do not establish priority.

The [external fixed-alphabet declaration](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L23-L30) and [its API witness](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L10-L19) use

```math
M=2\cdot32768\cdot 2^{32768}=2^{32784}.
```

The [rectangle and vertex definitions](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Basic.lean#L25-L37) and [full Index inputs](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Lifting.lean#L16-L17) match by reverse topological numbering. One valid vertex suffices at a sink. Take a connected simple source of order at least four with minimum middle edge cut $b$, both shores of size at least one third of the order. Its incidence stars have only the two trivial empty cuts. For $`d=\lceil b/3\rceil`$, $`3(d-1)\lt b`$. The [shore condition](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinSigns.lean#L22-L28) and [connected rational obstruction](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83) therefore exclude degree $d-1$ for the vertex relation. These declarations give

```math
d\le256\lceil\log_2(2s)\rceil,\qquad
\log_2 s\gt d/256-2 .
```

This is an external preprint premise at `1c9f5388130f439e65dc1f7cbf900ff4863ad0df`, inspected without rebuilding its library. It is distinct from the earlier draft tested in [direct.md](direct.md). Padding the alphabet supports larger ranges. Reversing that restriction is unjustified. Indeed a single $M$-address lookup has binary matrix rank $M$ by testing the single-one tables. Each small gadget has binary rank at most two, preserved under separate row and column selection. A single host star of degree $a$ computes a defect matrix of rank at most $2a+1$ by summing the incident matrices and charge. This rules out a one-lookup identity at smaller rank, without limiting indirect search reductions.

For the [historical general-host deduction](https://github.com/amcnamara/research-complexity/blob/b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/review.md), use a cubic source on $t$ vertices before subdividing one edge, $`b\ge t/4096`$, and place the unit charge at the subdivision. The tuple and data-tree guest has at most $`35tM^3`$ vertices plus edges. At each old vertex select the incident address tuple. For each edge enable the path through its addressed trees and link, carrying Bob's addressed bit. The extra tree delivers a charge bit to the selected subdivision tuple. Tree interiors cancel, so precisely the selected defective tuples survive. The source minimum has logarithm $`\Theta(t)`$ at this fixed $M$ by the degree comparison and the trivial row disclosure upper bound.

[Chuzhoy and Nimavat, v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) gives a minor budget $`\gamma N/\log_2 N`$ in **vertices plus edges** at fixed positive edge expansion and bounded degree. Take a sufficiently large multiple of six $t$ of order $`N/(M^3\log N)`$ within that budget. Medians in branch trees realize a subdivision of the subcubic guest. Copy data along each path and put zero elsewhere. A public mask with boundary the charge difference exists by connectivity and even difference parity. For mask bit $e$ and data bit $b'$ offer $`(e,e\oplus b')`$, using the enable bit as address or its unit vector as the inner-product reader. Only centers carry defects. Decode each to its old vertex. Pull back each rectangle once on each side and relabel its sink, even if it has several parents. This yields the conditional exponent $`\Omega(N/\log N)`$ for every prescribed host in the class. The map lies in the bounded-table class, so the ceiling (5) addresses precisely this type of comparison.

## Why the special grid works

The [eight-port family](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/proof.md#the-earlier-formula-also-has-the-full-exponent) uses $`N=8q^2`$ vertices, $`12q^2`$ edges and $`64q^2`$ two-address ports. Each pair of residues has an eight-cycle. Matching links implement the two horizontal and two vertical shears with offsets zero and one. The coarse graph uses the spectral input [Hoory, Linial and Wigderson, Construction 8.1 and Theorem 8.2](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65), with nonconstant eigenvalue bound $`5\sqrt 2`$.

Take $`L_0=100000M^3`$, $`q\ge L_0`$ and $`k=\lfloor q/L_0\rfloor`$. The [cell construction](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/minor.md) uses coarse cells with at most $`34M^3`$ guest vertices, $`51M^3`$ internal edges and $M$ links per forward move. This embeds the tuple graph for the coarse eight-port source as a subdivision in the fine host. The source middle cut is at least $`4k^2/45`$. Stop at the vertex answers in the preceding transfer, allowing any odd host charge by the public mask. The degree comparison gives

```math
\log_2 s\gt k^2/8640-2\ge N/(32\cdot8640\,L_0^2)-2
```

for both gadgets. Only the coarse source needs the degree input. This is a conditional consequence of the earlier graph construction. The separate [review](https://github.com/amcnamara/research-complexity/blob/a0606070193a14fb94d1edb1813b1e0a8b80bc05/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-regular/review.md) addressed a four-occurrence **formula** with an additional decoder. Its length parameter differs from $N$ here. Since $`g\le8`$ throughout this family, the linear exponent is compatible with all the obstructions above.

## What the older barriers cover

Earlier bounds below use cubic graphs with $n$ source edges and $N$ host vertices, normalizing a host edge count by the factor $3/2$ when necessary. They use one fixed decoder and the two-address host.

* [Literal slots](https://github.com/amcnamara/research-complexity/blob/bc2b95e7119189ad007626894671eda163fd2f95/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-literal/proof.md) and [their review](https://github.com/amcnamara/research-complexity/blob/66f2f8c303aca28d2ff5b0a79136794f5d4f0d15/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-literal/review.md) bound source cutwidth by $O(N/g)$ even without expansion. For expanding sources they give $`N=\Omega(ng)`$. The earlier [weak-expansion examples](https://github.com/amcnamara/research-complexity/blob/b7347e987b0d03737fdbbf5af34bd0b29707738a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-girth/girth.md) can save physical embedding size while [their source remains cheap](https://github.com/amcnamara/research-complexity/blob/b7347e987b0d03737fdbbf5af34bd0b29707738a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-girth/bypass.md#why-this-does-not-improve-a-lower-bound-on-every-expander). This is why (5) concerns all source subgraphs.
* [Sparse affine differences](https://github.com/amcnamara/research-complexity/blob/170abf95fa77b2c3801b32300815177af42f5ed6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-affine/proof.md) give $`N=\Omega_\rho(ng/k)`$ at most $2k$ cells per difference and fixed source expansion $`\rho`$. Common dense terms can cancel. Our bounded-table assumption on the pair itself need not hold there. Conversely, bounded-table functions here can use products of cells or arbitrary truth tables.
* [Dense affine comparison](https://github.com/amcnamara/research-complexity/blob/9a1fb5059bdf46acec9ebe16343cec733d22cd3e/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense/checks.md) allows a low-dimensional common part and gives an $`O_\rho(N/\log N)`$ ceiling for the typical cubic host in its sampling model. Its proposed worst-case criterion compares matching size minus binary rank on bipartite multigraph minors with fractional cycle packing. The nonlinear results here do not settle that graph inequality.
* The [previous tree descent](https://github.com/amcnamara/research-complexity/blob/47ee422b08686f3ae55820d3e2f07ce96348306b/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-component/upper.md) used cubic graphs and one bit per party. In (5) the width bound comes from a new separator argument and [Dvořák–Norin, Theorem 1](https://arxiv.org/pdf/1408.3869v2#page=2). The descent uses $M$ possible addresses per exposed edge. The projection count in (3) adapts the two counts in the affine proof to a retraction on locally attainable parity patterns. Earlier independent reviews do not verify either adaptation.

## Verification, novelty and next decision

I compared the shared research index, the local semantic collection and the offline scholarly index for Tseitin lifting, rectangle DAGs, girth and affine maps, local metric distortion and balanced separators. I queried references and citing papers for the [minor preprint](https://nimav.at/research/) at arXiv `1901.09349`, for Garg et al. at DOI `10.1145/3188745.3188838` and `10.4086/toc.2020.v016a013`, for [balanced separations](https://sergey-norin.github.io/publications.html) at arXiv `1408.3869` and DOI `10.1016/j.jctb.2018.12.007`, and for local embeddings at DOI `10.1145/1250790.1250883`. The two journal identifiers and the local embedding DOI did not yield resolved S2AG records. I checked the [authors' local embedding statement](https://www.cs.bgu.ac.il/~neimano/local29.pdf#page=3) separately. S2AG CS v2 is dated 2026-11-10 with CS-to-CS citing papers from 2020 and abstracts from 2018, arXiv metadata runs through 2026-12-25, and the Crossref-to-arXiv portion is from July 2026. Recent public notes and the December release require direct inspection. Edition coverage and independent priority are unresolved.

These are candidate hand proofs. [Cross.lean](Cross.lean) checks the forest and crossed-reader implications and [Pivot.lean](Pivot.lean) checks the alternating sum and its noncancellation. The two Python files test small examples separately. The walk, routing, separation, projection and path counts need independent review. The external papers and public Lean release are inputs to the historical comparison. No local test certifies those sources.

**Next decision.** Check (5) first, particularly the common fractional transition, contacts between nonconsecutive steps, and recursive path count in (1). For a direct approach test partition choices adapted to overlaps before seeking a selector, using the two chain covers as a positive and negative control. For sharper map losses the outstanding case is unrestricted table locations in two-bit inner product with superlinear distinct pair count. A proof about the actual host minimum would have to exploit more than the preimage comparison bounded here.

### Replay from the checkout root

The following expects the existing adjacent math checkout. Lean 4.19.0 at trust zero with the indicated Mathlib revision reported only `propext`, `Classical.choice` and `Quot.sound` on the six printed declarations.

```bash
set -eo pipefail
work="$PWD/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-loss"
python3 -B "$work/checks.py"
python3 -B "$work/tests.py"
node graph/github_math.cjs "$work"/*.md
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$`(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean`$' | paste -sd ':' -)"
lean --version
for unit in Cross Pivot; do
  lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/$unit.lean"
done
```
