# Native HC evidence and scope

**Decision for `native`, 26 December 2026.** Use the [integer schedule](panels.md) from [93befbf9](https://github.com/amcnamara/research-complexity/commit/93befbf9a8b9a266f076c9021e3482284191a891) for the exact benchmark, subject to the stated exponential monotone seed bound. With $`H=\lfloor\log n\rfloor-\lfloor\log\lfloor\log n\rfloor\rfloor`$, any diverging integer loss below $H$ gives a single nonnegative excluded budget if the loss is eventually at most $H$. A constant loss from $H$ depends on the degree excluded. The [common verifier](shared.md) also gives a candidate size lower bound on a larger range of blocks. All lengths count unordered edges. Both deductions allow arbitrary circuit redesign.

**Review priority.** Check the common verifier independently, especially the equality of the shifted mask with the full set of right mates, conversion into constant graph edges, and simultaneous room for filler vertices. At $`q=\lfloor(3/4)\log n\rfloor`$, equation (4) gives $`\log(s+2)=\Omega(n^{1/4})`$ from the seed. Reaching an all-polynomial bound at $`H-O(1)`$ would require reasoning beyond recovering one independently hard block. The upper comparison still has a growing gap. No implication about a different HC encoding, K3 or unrestricted circuit lower bounds is needed here.

## What changed relative to earlier work

* [Alon, Moitra and Sudakov, JEMS 2013, section 2.1 and Theorem 2.6](https://people.math.ethz.ch/~sudakovb/induced-matchings.pdf#page=4) give dense graphs with very large induced matchings. The distance band and short-vector count here also follow the approach of [Nunley v1, sections 12–13, 19 December 2026](https://hexagonmath.org/pdf/2612.04373v1#page=19). We need a matching identifiable in a small graph certificate. An arbitrary partition table with one entry per pair would exhaust the vertex allowance. A fixed coloring of left positions, sum vector and rank interval suffice. The reflected mask uses the sum even when individual digits carry.
* [Sheshadri v2, Lemma 18, pp. 31–32, 15 December 2026](https://arxiv.org/pdf/2608.07611v2#page=31) gives the disjoint packing order for increasing, polynomial-size tests on polylogarithmically many bits. His controls are separate for each matching. [Nunley, p. 19](https://hexagonmath.org/pdf/2612.04373v1#page=19) already uses shared slots with anchors and a special test. Our proof shares one binary verifier across chunks for any increasing seed with the specified near-linear witness checking cost, including sparse matching. It handles lengths up to $`M_v`$ in (4). The verifier hypothesis differs from Sheshadri's. Neither comparison establishes priority.
* [Nunley's Theorem 3, pp. 2–3](https://hexagonmath.org/pdf/2612.04373v1#page=2) with no special wires and fixed fan-in gives $`\log(s+q+2)=\Omega_\alpha(\min\{v^\alpha,v2^{-q/2}\})`$ for fixed $`0\lt\alpha\lt2/3`$, in a broader randomized real model with adaptive branches. Its floor threshold transfers to the ceiling target on odd $v$ by adjoining a universal vertex to an even graph on $`v-1`$ vertices. At the example budget the second term has order $`n^{1/8}`$. Equation (4) concerns the narrower exact Boolean model, with a different seed.
* The [Cslib Frontier source](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L183-L234) already supplies the degree-dependent leading terms at polynomial size for both roundings. We use only its sparse host input to the deterministic size calculation. See the [seed audit and charge for free constants](panels.md#seed-premise). The [prior local build](https://github.com/amcnamara/research-complexity/blob/f15a0436771080a73fd15ea04acf436351fb7098/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md) used the external toolchain. The project files here use Lean 4.19.0.
* [Thompson, Lemma 5 and section 4, 13 December 2026](https://zenodo.org/records/25165298/files/Negation_Bounds_for_CLIQUE_via_Edge_Packing.pdf#page=3) records the OR proof attributed to [Cruz, TR26-361](https://eccc.weizmann.ac.il/report/2026/361/). The [indexed copy](https://github.com/amcnamara/research-complexity/blob/f15a0436771080a73fd15ea04acf436351fb7098/metrics/2026-12-25-circuits/documents.tsv) was used for Thompson. The live ECCC download returned a maintenance page. The deterministic proof is included in full in the audit.

I treat the December manuscript claims as external preprints. The external Lean result has a prior build record, separate from independent peer review. For priority, I compared published program evidence, local public text and code, and web sources under clique negations, edge packing, induced matchings and shared panels. The semantic query fell back to lexical matches with stale or missing vectors. The academic graph covered the November 10 S2AG computer science snapshot, July Crossref-to-arXiv data and arXiv metadata through December 25. The Alon–Moitra–Sudakov preprint and conference DOI shared 26 indexed citations. The journal and Thompson DOIs had no resolved S2AG ID. A conflicting title for the Sheshadri identifier made that citation trail unreliable. I used the primary v2 PDF. Priority and later corrections remain open.

## Verification boundary

From the repository root with the pinned Lean toolchain, Python 3.10 or later and Node on PATH, run

```sh
d=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native
python3 -B "$d/fixtures.py"
python3 -B "$d/arrays.py"
(cd lean && lean --trust=0 -DwarningAsError=true "../$d/Midpoint.lean" &&
  lean --trust=0 -DwarningAsError=true "../$d/Budget.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

| Evidence | Checked |
|---|---|
| [Midpoint.lean](Midpoint.lean) | `mirror`, `identity` and `induced` over integer coordinates. `routed` and `addresses` give zero-filled shifts and the exact reflected set assuming the stored mask and shift sum. `flags` proves both directions given one decoded block, diagonal readings, free crosses and monotonicity. |
| [Budget.lean](Budget.lean) | `capacity` combines triangular length, group and density inequalities. `schedule` derives $`2^q\le B`$ and $`n^A\lt2^{\lfloor m/c\rfloor}`$ from the displayed capacity and integer logarithm conditions. It uses addition so natural subtraction cannot silently round a negative budget up to zero. |
| [fixtures.py](fixtures.py) | 96 intact rows, 160 rows with faults, 8,446 checks of the integer schedule. |
| [arrays.py](arrays.py) | 21,844 compactions on all mask and bit pairs through seven positions. Tested every shift on those masks. Two small grids checked 47,400 ordered crosses, 22,084 complete chunks including 64 beyond the first, and 194,244 incomplete tails across two chunk sizes. These grids test indexing and geometry only. |

All eight public Lean statements passed with `--trust=0`. The axiom sets are empty for `flags`, `propext` and `Quot.sound` for six statements, with `Classical.choice` also reported for `addresses`. There is no `sorryAx`. The concentration and color bounds, verifier size, slot implementation, clique saturation, circuit extraction, seed application and asymptotics are hand arguments. No independent CHECK verdict is claimed.
