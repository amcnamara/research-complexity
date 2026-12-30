# Overlapping first layers in the intact-row product

**BRIDGE · [signed](../../../../../../OBLIGATIONS.md) · author candidate · 30 December 2026 UTC.** Starting revision `be42438ee6e75f638e3255a2c3c58ec709a97026`. Here $`n=p=m`$ is the matrix order, so the word length in [Mixed faces](../../../../SPRINT.md) is $`3n`$.

## Decision and scope

**The unrestricted five-halves question remains open.** There is a quantitative incidence tradeoff and a limit on what individual restrictions can prove. I obtained neither a universal $`\Omega(n^{5/2})`$ bound nor an $`o(n^{5/2})`$ product. The following are separate sufficient obstructions.

Use one deterministic graph of arbitrary real affine operations and binary maxima. Count all separate preprocessing and two successive parallel layers of mixed maxima with arbitrary affine sharing and affine outputs. Write $`N_1,N_2`$ for their physical mixed counts. For $`B\in[0,1]^{n\times n}`$ and real $Z$ of entrywise sum norm one, every output $`T_j`$ must equal $`q^\top Z`$ whenever $`B_j=q`$ is binary, with every other row arbitrary. All lower bounds hold on the full entrywise unit box as well. No randomness or error is available in the graph.

Assign each first gap to one group of rows. For a group of size below $`2\lfloor\sqrt n\rfloor`$ allow arbitrary flag controls on its rows. For larger groups use the [specified shared maxima per column](incidence.md), at most $c$ with $c$ fixed, as in [the disjoint result](../mf-two-layers/groups.md) at `4ce3bcd38c5a04ba2d29f1592587d1b9367820ad`. Allow any intersections. A row's incidence counts the groups containing it.

| Evidence | Consequence |
|---|---|
| [Weighted restriction, (1)](incidence.md) · `2f67c00f764ff624bf2d567fd4597570d4061be8` | If a fixed positive fraction of rows have incidence at most $`\Delta=o(\sqrt{\log n})`$, the count is $`\Omega(n^{2+1/F}/c)`$ with $`F=\lfloor(\Delta+2)^2/4\rfloor`$. The other rows have no incidence cap. At incidence one this recovers five halves. |
| [Changing signs, (4)](faces.md) · `652b3fe6851cc76159564c7377622467cedc9784` | Even without any restriction on the first controls, five halves holds if the sum of the dimensions contributed by visible second gaps changing sign on intact faces leaves a constant fraction of $`n(n^2-1)`$ uncovered. This includes fixed weak signs, allowing conflicting choices. Section 6 allows signed cancellations. |
| [Small and large groups, (8)–(10)](stress.md) · `ed17f6191fbcc1b17c3e0ea76ef0f4650423e42a` | If a constant fraction of rows meet only small groups, incidence two there gives $`\Omega(n^{7/3})`$ and unbounded incidence gives $`\Omega(n^{9/4})`$. For all large groups with $`R\ge16\log n`$ compatible maximizing rows per observation the bound is $`\Omega(n^2 R/\log n)`$. |
| [Adverse tests, §§3–5](stress.md) · same revision | The two small-group powers are sharp for individual star rank tests. With one distinct large group per gap and only one observation per column, a quadratic first layer can make even quadratic second counts pass all those tests. These examples supply no product outputs. |

## A further test for merging directions

Here is the last hand argument. It gives five halves for arbitrary small-group incidence under a condition on the second directions at **one common base**. It permits arbitrary changes of second signs.

Use the [notation of the two layers](faces.md) on a table ball centered at $`Z_0`$, tangent dimension $`d=n^2-1`$. At the all-zero flag input choose the actual first signs $`\sigma_i`$ at the center, breaking ties either way. Form the list of distinct nonzero lines of

```math
 z_s^0=w_s+\sum_i C_{si}\sigma_i v_i .
```

For each $j$ vary only row $j$ on the union of the segments from zero to the unit vectors. Let $`S_j`$ span the first table forms whose gaps tie anywhere on this star at $`Z_0`$, and let $`r_j=\dim S_j`$. In the quotient $`V^*/S_j`$ let $`m_j`$ count the distinct nonzero lines receiving **at least two different original lines** of the list. Then

```math
 N_2\ \ge\ \sum_j\max\{0,d-r_j-m_j\}. \qquad (12)
```

To prove it, restrict the table to the common kernel of $`S_j`$ about the center, separately for each $j$. The tied forms vanish there. All other first signs stay fixed over the whole star on a sufficiently small ball by compactness, as in [the previous (9)](../mf-two-layers/fanout.md). The second slopes are exactly the projected $`z_s^0`$. For each projected line, its aggregate contribution to every output is table-affine at the endpoints, by isolation of nonparallel breaks. For all rows other than $j$ the contribution is affine throughout the star and its slope is constant by continuity and finiteness, since those rows stay intact at zero. The bypass slopes are constant as well.

The prescribed differences at row $j$ span the full quotient. At least $`d-r_j`$ projected lines must change their aggregate output slope, and at least $`d-r_j-m_j`$ of those have just one original line. For each such original line $L$ the span of the output vectors $`D_{\cdot,s}`$ of gates on $L$ contains a nonzero vector supported entirely on output row $j$. Indeed, factor a generator of the projected line out of the slope difference for a witnessing pair of endpoints. The coefficient vector belongs to that span and all other output rows have zero difference. For fixed $L$ the vectors for distinct $j$ are independent by disjoint support. The number of rows charging this line is therefore at most its physical gate count. Sum over the original lines to get (12), even though the projections differed.

For example, assume every sublist of at most $d$ original lines has independent representatives. If $`2(r_j+1)\le d`$, then $`m_j\le r_j`$. Otherwise pick pairs from $`r_j+1`$ merged lines. Their $`2(r_j+1)`$ original representatives would be independent but their span has dimension at most $`r_j+(r_j+1)`$ by projection. When $`2(r_j+1)\gt d`$ the lower bound $`d-1-2r_j`$ is already nonpositive. Thus $`N_2\ge n(d-1)-2\sum_j r_j`$. For the small-group corollary choose $`Z_0`$ off every nonconstant first wall at zero flags, possible within any open cell. Test the independence hypothesis at that same center. A gap independent of row $j$ then cannot contribute a nonzero tying form on its star. If all groups are small this gives $`\sum_j r_j\le 2\lfloor\sqrt n\rfloor N_1`$ by counting the rows in the assigned group of each first gate. Hence

```math
 N_2+4\lfloor\sqrt n\rfloor N_1\ \ge\ n(n^2-2)
```

under the stated independence condition. Proportional copies are permitted. Arbitrary affine wiring can create many more dependencies between distinct lines, and large groups can make the sum of ranks large. Equation (12) alone does not control those cases.

## Consequence for support

The [previous two-layer construction](../mf-two-layers/result.md) at `4ce3bcd38c5a04ba2d29f1592587d1b9367820ad` gives $`O(n^{2.6251})`$ for the product. The [convex completion, (8)–(11)](../mf-convex/completion.md) at `0278262bb61fd49291925b40d39db9058f33589e` consumes two paid copies and quadratic overhead. It gives a convex positively homogeneous majorant in the projection with local equality near the prescribed tests. Even at a price supported on a single positive unit mixed coordinate it returns four against support one. The reduction is sufficient in that direction only. No necessity of the product for a scalar graph, no all-price support identity and no change in the unrestricted signed proof obligation follow here.

## Comparison and verification status

The previous disjoint selection cannot directly handle one group per gap. [Panigrahy, Talwar and Wieder, §2.1, proof of Theorem 2.1](https://arxiv.org/pdf/1005.0418#page=8) sample cells to cover whole query neighborhoods in a near-neighbor data structure. [Golovnev, Gur and Shinkar, Theorems 1–2](https://arxiv.org/pdf/2108.05970#page=2) relate sampling to dense subgraphs for nonadaptive data structures. Here groups have physical gate weights, and an expensive group can instead be frozen by fixing real background rows before sampling. [Qi et al., Theorem 2](https://arxiv.org/pdf/1612.00593#page=5) use critical points for coordinatewise maximum pooling on a given input. Here each fixing must dominate every allowed motion of every remaining participant, for possibly incompatible group functions. [Dereich and Kassing, Lemma 3.1](https://arxiv.org/pdf/2108.05643#page=5) characterize shallow ReLU breaks. The extra step in (4) is to use linear constraints from simultaneous intact faces and their intersections. The topological premise of (2) is identified in [the proof](incidence.md).

**Priority open.** I searched program and combined semantic records for sampling, row restrictions, shared hinge directions and pooling, and checked the academic graph around the cited comparisons. Both citation directions were sampled under arXiv 1005.0418, 2108.05970, 1612.00593 and 2108.05643 and DOIs `10.1109/FOCS.2010.82`, `10.1137/1.9781611977585.ch26`, `10.1109/CVPR.2017.16` and `10.1016/j.neunet.2022.01.006`. The S2AG CS v2 snapshot of 2026-11-10 filters both endpoints to CS, citing years from 2020 and abstracts from 2018. ArXiv release 316 included updates through 2026-12-29, Crossref links were from July 2026 and OpenAlex coverage partial. The SODA and Neural Networks DOIs were unresolved locally, some reference lists were empty and two broad abstract queries exhausted temporary space. Title and identifier checks and the primary statements above were available.

The three linked proofs and (12) are author arguments. There is no independent review claimed. [Sample.lean](Sample.lean) checks the common sample implication and [Reference.lean](Reference.lean) the linear reference lemma. Neither formalizes the whole lower bound. Reproduce from the repository root with the pinned Lean 4.19 toolchain and neighboring mathlib build. The two axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-overlap
for f in weights faces stress; do python3 -B "$`d/`$f.py"; done
node graph/github_math.cjs "$d"/*.md
(
  cd lean
  export LEAN_PATH="$`(printf '%s:' "`$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Sample Reference; do
    "$`HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../`$d/$f.lean"
  done
)
node --test graph/test_markdown_math.cjs
```

[Weights](weights.py), [faces](faces.py) and [stress cases](stress.py) exercise the indicated finite selections, ties, projections' sampling charge and overlap patterns. The exact counts and limits of each test are in the respective notes. No finite test establishes the asymptotic bounds.
