# Existence gives no polynomial bound for a common direction vector

**ELIMINATION · [reuse](../../../../../../OBLIGATIONS.md) · candidate counterexample.** The answer to [the earlier question after (19)](https://github.com/amcnamara/research-complexity/blob/3fbb560106a30db5990720d68f526938f4c76ab6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-shared-wire/directions.md#existence-of-a-common-vector) is **no**. Even when $H$ has $`O(n\log n)`$ binary gates, the witnesses exist and the pivotal set is connected, every valid positive vector can require $`\exp(\Omega(n^{1/14}\log n))`$ gates jointly. One fixed output suffices for the lower bound. Each actual compatible guard in this family can be replaced by a constant. A separate result below treats one actual guard without the connectivity assumption.

## What is hard

Use binary AND and OR, single-charge shared gates, free constants, inputs and fan-out, arbitrary depth and nonuniform redesign. For $`W=\{x:H(x,0)=0,\ H(x,1)=1\}`$ write $`Q(H)`$ for the least size of a positive vector $T$ on all raw inputs whose zero positions $Z(x)$ satisfy

```math
x\cap Z(x),\ x\cup Z(x)\in W\quad (x\in W).
```

* **[Transfer, (1)–(5)](transfer.md).** Start with positive circuits accepting a positive witness and detecting failure of a negative witness. Use $s$ pairs of bits to encode the two witnesses and nine extra tags. If $M$ is the minimum positive size separating the two projected input sets, then $`M\le Q(H)\le M+2s+28`$. Two triangles force one shared tag output, with all witness bits and tags pinned to constants, to separate the two sets. The upper construction provides one joint vector. Taking minimal pivots below the intersections and maximal pivots above the unions supplies exactly the required witnesses. No choices of the witnesses are fixed for the lower bound.
* **[Connected hard family, (6)–(7)](lower.md).** Use the clique versus coloring pair. We include a self-contained version of the classical monotone approximation proof. No external matching assumption enters. The pivotal set connects by single-bit changes. The proof also gives examples with exponentially many equally cheap extensions of an optimum, with one component or exponentially many components. Corresponding easy families have zero joint cost. The lower bound persists after projecting away the added factors.
* **[One versus two free bits, (8)](pairs.md).** It is enough to require the same positive outputs for the two cofactor guards on the listed fifteen free pairs with arbitrary pins. Every single-free-bit test is simultaneously affordable at cost at most $`nh`$ when $H$ has size $h$. In the connected example even the earlier whole-cube criterion admits constant preferences before the individual replies. Requiring success across restrictions changes the price.

## What one fixed guard would imply

**[Ten-pair equivalence, (9)–(13)](guard.md).** Start with any total increasing $`f(x)=H(x,\neg G(x))`$ of joint binary cost $B$ and one shared NOT. Let $P$ be the least positive cost agreeing with $f$ on its pivots. Build a new increasing bit with 14 extra inputs, at most $`2B+36`$ binary gates and one NOT. For this new source, let $`Q_{10}`$ be the least cost of positive signals shared across tests of **its own guard** on ten fixed coordinate pairs. The same signals must work under the other input pins. Write $`Q_{\rm all}`$ for agreement with this guard on all faces. Then

```math
Q_{10}\le Q_{\rm all}\le P\le9Q_{10}+9,
\qquad P\le S_0(f)\le P+h .
```

Only one specified corner per pair per original word is needed for the extraction. Even the nine remaining specified squares after any single omission admit a constant vector. This omission control fixes the other tags as in the construction.

Thus a polynomial bound for the single-guard ten-pair test would imply polynomial deletion of the last NOT. Positive deletion supplies such vectors in the other direction. The hard family for two guards gives no single-guard lower bound. The ten-pair equivalence does not resolve the unrestricted comparison in the [sprint](../../../../SPRINT.md).

**Decision.** Retire the inference from feasibility of (19) alone to a cheap vector. The next test worth independent review is the ten-pair equivalence, including the fixed corner and size accounting. To advance the one-guard route, a distinct question is whether the ten simultaneous requirements enforce a cheaper separator using the other positive gates of that same source. The two-guard lower bound cannot be used without preserving the common vector when the guard changes.

## Comparisons and priority

* **Internal starting point.** [The prior transfer](https://github.com/amcnamara/research-complexity/blob/3fbb560106a30db5990720d68f526938f4c76ab6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-shared-wire/directions.md) characterized existence at unrestricted cost. Its union over pivots costs up to $`2n|W|`$. Its [cyclic rule on triples](https://github.com/amcnamara/research-complexity/blob/3fbb560106a30db5990720d68f526938f4c76ab6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-shared-wire/grid.md) supplies a control outside constant preferences. The new lower bound projects from every feasible vector, regardless of the particular construction or compression.
* **Monotone interpolation.** The projected graph pair and its hardness are classical. See [Alon and Boppana, 1987](https://doi.org/10.1007/BF02579196), especially the [separation observation on p. 21](https://web.math.princeton.edu/~nalon/PDFS/Publications/The%20monotone%20circuit%20complexity%20of%20Boolean%20functions.pdf#page=21). [Krajíček and Oliveira, Theorem 2](https://arxiv.org/pdf/1704.06241v3#page=3), [journal reference](https://doi.org/10.4086/cjtcs.2018.001), study a version with restricted local oracles. We have ordinary positive circuits. The [Cslib Frontier resolution source, lines 92–119](https://github.com/cslib-community/cslib-frontier/blob/5e232e88820c060d511553d42682003091bc816a/CslibFrontier/Logics/Propositional/Resolution/CliqueColoring.lean#L92-L119) identifies interpolants with separators and extracts a circuit from a refutation. Our input is a positive continuation. We extract the separator from the directions themselves, and build all directions back from it. No resolution or oracle hypothesis is used.
* **Negative literal replacement.** [Dunne, Theorems 3.3–3.4](https://assets.cambridge.org/97805214/08264/excerpt/9780521408264_excerpt.pdf#page=10) asks for replacements across networks for a fixed function. Here the two-guard test fixes the continuation across restrictions, and the ten-pair construction fixes both the continuation and guard. [Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) use weight intervals for fixed savings. The class threshold in §6 is separate. The [Cslib Frontier attachment transfer](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.lean) permits a nonmonotone attached bit. Formula (12) gives one total increasing bit throughout. We read the external formal statements without rebuilding their libraries.
* **Coverage.** Searches used the program and shared indexes, the academic graph and public texts under monotone interpolation, clique versus coloring, positive selectors, pseudo-complements and negation elimination. Some local vectors were stale. The discovery snapshot is partial S2AG CS v2 from 10 November 2026 with citing years from 2020 and abstracts from 2018, Crossref to arXiv through July 2026 and arXiv metadata through 25 December 2026. Both citation directions were queried. The Alon–Boppana DOI returned 61 incoming and no local outgoing edges. For Krajíček–Oliveira the arXiv and journal identifiers resolve together, with four incoming and no outgoing edges. Selected indexed texts and web checks cannot exclude other formulations. Priority of the reductions remains open.

## Verification and replay

Run from the checkout root with Python 3.12 or later and Lean 4.19.0 from `lean/lean-toolchain`.

```sh
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-directions
python3 -B "$d/check.py"
python3 -B "$d/guard.py"
for file in Transfer Guard
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$file.lean")
done
node graph/github_math.cjs "$d"/*.md
```

| Artifact | Verified scope |
|---|---|
| [Transfer.lean](Transfer.lean) | `Directions.projection` and `projectionPairs` prove the forced increasing separator. `decreasing`, `realization` and `equivalence` prove the reverse construction and semantic equivalence for arbitrary positive verifiers. The tag cases use the pinned release's experimental `grind` tactic with its experimental notice locally disabled. |
| [Guard.lean](Guard.lean) | `Guard.source` and `pivotal` check the lifted bit and pivots. `plus`, `minus`, `cycles`, `projection` and `increasing` check the masks, unsatisfiable demands and extraction from the specified corners under tag and data monotonicity. |
| [check.py](check.py) | All 539 permitted tag and mode cases, the two possible orientations per cycle, all 400 pairs of positive three-input verifiers with one data bit and one witness pair each. All 81 distinct pivotal sets were connected, 175 verifier pairs separable, 241 working constructions checked over 132,154 pivotal cases. Also checks the gate counts on those examples and the component controls through three triples and three pairs. |
| [guard.py](guard.py) | Regenerates every Lean mask, tests the 25 cross comparisons and 512 signed assignments, and checks 98,304 ordered cofactor, guard and tag cases. A lifted two-bit source with both pivotal colors gives 65,536 inputs and 93,560 agreement tests over all pins of the ten pairs. |

The printed Lean dependencies are subsets of `propext`, `Classical.choice` and `Quot.sound`. Gate counts, the monotone approximation bound, connectivity, the incidence-witness deduction, the upper price for one actual guard and the omission argument are hand proofs. The finite checks are reproducible controls. This return has no independent review.
