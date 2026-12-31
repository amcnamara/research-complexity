# What the simultaneous query price buys

**TRANSFER · author handback.** For $`u=\lfloor n/5\rfloor\ge128`$, $`r=\lceil5\log_2u\rceil`$ and $`b=\lfloor n/(2r)\rfloor`$, [both reductions hold](transfer.md). A single test direction chosen after the dictionary detects every deficient list, even if the list depends on the test. Successive restrictions charge distinct work on one path.

| Representation | Proven lower bound | Ceiling on the right side from CONSTRUCT |
|---|---|---|
| Signed affine graph on all real prices, including uniform bounded absolute error | $`G(n)\ge bT(u)`$ | $`bT(u)=O(n^3\log\log n/\log^2 n)`$ |
| Fixed pair with free equations, arbitrary affine projections and possibly unbounded fibers | $`V(n)\ge P_+(n)\ge bT(u)`$, where $`P_+`$ charges only the positive lift | $`bT(u)=O(n^3\log\log n/\log^2 n)`$ |

The [independent CHECK](https://github.com/amcnamara/research-complexity/blob/bdbe4b7ebf9e985aafd91182e8954164729638d0/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/results/slq-check.json) confirmed the two original inequalities on the pinned argument. The positive-only strengthening, single-test proof and adverse examples here are author results. [CONSTRUCT's handback](https://github.com/amcnamara/research-complexity/blob/3c37c6027079c26f98b873eb820c34210e9ec46d/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/results/slq-construct.json) refutes (1) at author level. The ceilings use that work, with credit to TENSOR for the parallel digit idea, the supervisor for the rectangular refinement and Lee for the underlying fixed-count result and surviving product estimate. [The rate derivation and credits](addresses.md) supersede the two earlier upper estimates in this ticket. They impose no upper bound on either physical model.

**Remaining thresholds.** By [the separate calculations](ceiling.md), $`T(u)=\Omega(u^2/\log u)`$ would give $`\Omega(n^3/\log^2 n)`$ for each, and $`T(u)=\Omega(u^{3/2})`$ would give $`\Omega(n^{5/2}/\log n)`$ for each. Neither premise follows here. The older reviewed counting baseline of $`\Omega(n^2\log n)`$ for each remains stronger than the consequence of the elementary query estimates. No class conclusion.

## Which information is lost?

* [Full prices](ceiling.md) can have one independent list with positive affine coefficients throughout the whole unit ball. This uses extra directions already in the price space.
* [Before a left inverse](compatibility.md), two equal positive sums of active columns cannot jointly span a nonzero pulled price on just the retained labels. The first hidden-coordinate construction meets the exact individual price-cone requirements on each orthant and violates this necessary joint condition.
* [Adding bit-pair and address equations](addresses.md) removes that failure at the sharper rate. Every two selected cones agree on common coefficients throughout their intersection. Thus even the additional equal-sum test is insufficient by itself. Rechecking the residual storage at each step does not repair the relaxation.

**Next decision.** To improve the price by a different argument, keep a requirement on the whole representation. For lifts, try a nonnegative combination *outside* every selected list whose bound conflicts with the common right-hand sides on the selected optimizer faces. For graphs, the same triangular correction must determine all forward signs on all inputs. Pairwise agreements of selected cones alone supply neither requirement. The inverse problem of realizing these dictionaries is open here.

## Closest comparisons and scope

The [pre-launch note](https://github.com/amcnamara/research-complexity/blob/2bd7508b0fec6dd454d9c441a1be88bca1313bd2/programs/geometric-complexity/sprints/simultaneous-linear-queries/TRANSFER.md) and [RECURSE's sign iteration (19)](https://github.com/amcnamara/research-complexity/blob/84256cd220b5ec5739d76f49bfd178853459c594/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md) are the closest internal precedents. [The proof](transfer.md#provenance-and-formal-boundary) records the weighted exposure, columns, zero pins and revisions. The following external comparisons do not supply either transfer premise.

* Hertrich and Loho [v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) bound virtual extension complexity by four times rank-two maxout network complexity. [Lemma 4.4](https://arxiv.org/pdf/2411.03006v4#page=14) supplies the optimal-face sum identity. The factor-four comparison alone would lose a factor when used to price a network from a pair. The graph argument here counts strict physical maxima directly. Black, Hertrich, Kober and Loho [v1, Theorem 1.1](https://arxiv.org/pdf/2610.15909v1#page=2) give exponential ordinary complexity but virtual cost $`O(n^8)`$ for their even-order odd-component example. A large ordinary lift cost alone cannot justify the step for arbitrary summands.
* Natarajan Ramamoorthy and Rashtchian [v1, Theorems 1–2](https://arxiv.org/pdf/1910.11921v1#page=7) and [ITCS 2020, Theorem 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol151-itcs2020/LIPIcs.ITCS.2020.35/LIPIcs.ITCS.2020.35.pdf#page=6) concern binary Hamming rigidity. For example, in dimension $`D=u^2`$ at redundancy $`D/2`$ the rank-one set gives order at least $`\sqrt D`$ in their systematic model. Raw bits and a common binary redundancy subspace are part of that accounting. Here a scalar can be any real linear functional, all reads are charged, and the cubic store can exceed the raw dimension. A rank-one test over binary inputs does not supply the real, dictionary-dependent test (2).
* Clifford, Grønlund and Larsen [v1, Theorem 3](https://arxiv.org/pdf/1504.01836v1#page=8) charge $S$ cells of $w$ bits on the full finite-field matrix-vector problem. The first term inside their minimum is of order $`u\log |F|/\log(Sw/(u^2\log |F|))`$. Even substituting $`S=u^3`$, $`|F|=u^{\Theta(1)}`$ and $`w=\Theta(\log |F|)`$ gives just linear order there. The unrestricted real encoding lacks the finite-bit premise in the first place.
* Garg et al. [CCC 2026, Section 1 and Theorems 9 and 34](https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/html/LIPIcs.CCC.2026.41/LIPIcs.CCC.2026.41.html) use systematic storage with auxiliary bits. Their matrix-power bounds of order $`n^4/r`$ total probes for the full approximate output have redundancy ranges ending at most at $`n^2/1000`$ bits for large $n$. They charge access to native entries with redundancy. Our observations are arbitrary coded scalars with no separate input and the requested answers are different.
* [Lee v2, Lemmas 5.1–5.2](https://arxiv.org/pdf/2612.07975v2#page=7) concern the restricted tensor and simultaneous binary extraction. The [newer price computation](addresses.md#sharper-input-and-both-ceilings) uses CONSTRUCT's explicit application with a linear digit address and an unchanged output form across alternatives. No general rank-to-small-alphabet implication is assumed.

**Priority open.** I searched the programs and history indexes for price embeddings and matrix-vector queries, used semantic paper search for virtual extension complexity and networks, and checked public primary statements and the offline academic graph. Local coverage included arXiv 316 with updates through 29 December 2026, S2AG CS v2 of 10 November and Crossref-to-arXiv links from July. I checked references and citations by arXiv ID and available publication DOI for the network, rigidity, cell-probe and query-with-sketch comparisons. Coverage was incomplete. The legacy index reported staleness, ITCS and the SIAM DOI lacked local identifier matches, some citation directions were empty and Lee lacked an S2AG corpus match. I used the stated arXiv versions for the network and cell-probe comparisons. I could not verify the text of the separate [Choi preprint lead](https://aixiv.online/abs/2612.08148) beyond the finite-field abstract. No absence or priority claim relies on a search miss.

## Reproduction

The linked notes distinguish the hand proofs from the ten Lean declarations and finite examples. All ten axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. There is no end-to-end formalization of either representation model. Replay from the root using the pinned toolchain and adjacent Mathlib cache.

```sh
set -e
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-transfer
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Charge Prices Compatibility Addresses; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
python3 -B "$d/stress.py"
python3 -B "$d/addresses.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
