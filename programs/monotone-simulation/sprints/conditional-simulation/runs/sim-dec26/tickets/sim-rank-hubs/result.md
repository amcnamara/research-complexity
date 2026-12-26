# Concentrated edge reuse does not suffice for directional covers

**RANK · reuse · candidate.** On native HALF-CLIQUE, concentrating occurrences on hubs cannot give sublinear rank using a bounded number of true comparisons from a polynomial pool of nonnegative weighted sums of fixed-arity increasing features. In fact **every edge can occur arbitrarily often**, including in every comparison. This resolves the method test beyond one common exceptional set or different sets per comparison. The restriction on the type and simultaneous number of comparisons is essential to the claim. The unrestricted conditional scalar budget remains open.

## Decision and theorem

Use $`n=\binom v2`$ labelled bits, clique order $`h=\lceil v/2\rceil`$ and all sufficiently large triangular lengths. Let $R$ be one nondecreasing rank with $K$ levels. At the actual rank a yes must enable some name at most its weight, and every name enabled on a no must be at least its weight. Allow repeated names and arbitrary off-rank behavior. Use a polynomial list of raw conjunctions as guards, with no length restriction. On each yes of rank $i$, suppose at most $`b-1`$ true comparisons from one polynomial pool imply $`R\ge i`$ on every input. Each comparison thresholds a nonnegative sum of increasing Boolean features on at most $r$ edges each. The choices may depend on the input. Count one more comparison for the witnessing guard.

For fixed $r$ and $`1\le b\le n^{1/(16\cdot 3^{2r})}`$, the [main bound](chains.md) is

```math
Kb=\Omega_r(n).
```

For fixed $`b\ge2`$ this is tight in order, since rank equal to weight uses $`n+1`$ levels and always gives a tie. The lower bound grants the rank and comparison implementation for free. A positive circuit for each threshold does not imply that any such short certificate exists.

The proof actually tests one ordered pair of weights per level, starting at the clique edge count plus one third of the remaining edges rounded down. It allows arbitrary omission of whole pairs, with fresh circuits and renumbered ranks on the retained schedule. The lower bound in this formulation concerns the original number of pairs. Only the yes inputs at exact retained hits require certificates. Indeed it suffices that the selected tests imply strictly larger rank on the corresponding heavier no inputs. This also applies to certificates for the odd cuts of a scalar transcript directly.

**Receiving decision.** Adopt the [supervisor's retained-pair induction](https://github.com/amcnamara/research-complexity/blob/6782aa74535cb0831270123addf3395ad043a01a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/retained-pairs.md) on the shifted weights. All original positions consume optional edges. Only retained pairs charge the rank. This defeats one actual [SYNTH schedule, (5)–(8)](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md#a-polynomial-number-of-schedules) even allowing a separate design per leaf, as shown [here](chains.md#which-schedule-is-defeated). The [supervisor's larger guard dictionary](https://github.com/amcnamara/research-complexity/blob/809a9abb7675213f6b35b8ff9a40c697da01af30/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-122218-alignment.md) uses the jointly light model below. It is separate from this theorem with polynomial pool and list bounds.

## Why high occurrence was a real issue

The [parent argument (8)](https://github.com/amcnamara/research-complexity/blob/83b013d98e1c1963e6bd3293fcd0208432484bdb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers/features.md) replaces lost features one by one. Its rank price loses the maximum occurrence count per edge per comparison. A triangle sum has $`v-2`$ occurrences per edge. Moreover [star comparisons](avoid.md#a-diagnostic-star-example) pass the parent's disjoint-clique test with two levels and only $`v-1`$ exceptional edges apiece. They can identify the core from a vertex's neighbors there. The same rule has false positives on native graphs.

1. [Plant a clique with noisy cross edges](plant.md). Permanent zeros block competing cliques. Some other edges are permanently present. Still others can be added later. If each selected certificate leaves $`\beta n`$ jointly light edges, a few high-incidence vertices per test and their internal assignments suffice to control the changes. This works even if no edge is light throughout the pool.
2. [Remove the lightness premise](packing.md). For each decrease scale allocate portions of feature weights to candidate pivots, capping both the amount per pivot and the dependence on any outside vertex. Any unallocated amount for an unsaturated pivot must meet a saturated vertex. Fix edges internal to these vertices at the next level, considering every assignment. After at most $`2r`$ rounds, a large-loss edge avoiding these vertices must have received substantial weight in some round. Concentration gives many optional edges that can realize comparable gains individually. A successful feature can pay for only one of these pivots.
3. [Account for all later swaps](chains.md#keeping-the-optional-edges-usable). Geometrically spaced loss positions suffice, so the anchor sets still leave many core edges. A capacity argument and one potential control the fresh edges even as the comparisons change. Replacing the loss preserves the guard and the certificate on a heavier no. Restoring the deleted edge forces the rank increase.

## What can actually be avoided?

| Scope | Guarantee from [the comparison](avoid.md) |
|---|---|
| A common set of $t$ exceptional edges | A completely free vertex subset has size at least $`v^2/(v+2t)`$, tight for unions of equal cliques. Adjust parity for native padding. |
| Fixing common bits for the whole proof | Even if only a fixed positive fraction of all edges is free, one fixing leaves a hard family. Here locality need hold only after that fixing. |
| Different sets, one certificate | At most $`(b-1)t`$ excluded edges for sets of size at most $t$. The [first proof](plant.md) only needs a positive fraction left jointly, for fixed parameters. |
| Arbitrary occurrences at fixed original arity | No exceptional sets need be avoided. The main theorem includes weighted triangles and higher fixed arities. |
| Locality only after fixing each comparison's own bits | Up to $`n^{1/(16\cdot 3^{2r})}`$ such bits per comparison fit the enlarged packing. With residual occurrence bound $D$, the parent argument instead tolerates a small constant times $`v/(bD)`$ bits when $`bD=o(v/\log n)`$, with conclusion $`KbD=\Omega_r(n)`$. |

## Price and first missing premise

The [price ledger](price.md) counts local functions, score thresholds, unions of certificate terms, all shared cuts, guards, equality and the selector. Under the explicit external assumption of ordinary size $`s\le n^A`$ eventually for fixed $A$, positive rank price $S$, $B$ raw entries and $T$ raw occurrences give a same-length receiver with $`\lceil\log_2 K\rceil`$ NOTs and $`S+T+2B+2(n+1)s+O(n^3+K)`$ binary gates. Count input negations. Wires, constants and fan-out are free. The proof uses no random bits in the final exact nonuniform circuit.

For any exact circuit with $q$ NOTs whose odd transcript cuts have the specified $b$-test certificates, $`2^q b=\Omega_r(n)`$. Even if all the cuts have polynomial positive price, they may require many simultaneous tests. Ordinary polynomial size alone does not supply this additional certificate condition. The [unrestricted cover equivalence](https://github.com/amcnamara/research-complexity/blob/83b013d98e1c1963e6bd3293fcd0208432484bdb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers/diagonal.md#why-arbitrary-ranks-are-the-core-difficulty) is untouched. No improvement of either the native or K3 conditional upper budget is claimed.

**Next decision.** Retire high occurrence alone as an escape for bounded certificates of these scores. A distinct test would allow one extra threshold layer, for example a sum of many degree-threshold indicators as a single comparison. A pivotal witness there can need a growing number of permanent marks. The constant success probability in the packing proof would need replacement. First test the degree-count rule on the planted family, since it already works on the old disjoint examples.

## Evidence, prior work and verification

* [McDiarmid's bounded differences method](https://doi.org/10.1017/CBO9781107359949.008), in the form of [Warnke, Theorem 1](https://arxiv.org/pdf/1212.5796#page=2), is the established concentration input. [Gavinsky, Lovett, Saks and Srinivasan, Theorem 1.1](https://arxiv.org/pdf/1205.1478#page=2) controls sums of indicators with a bound on how often a random input is read. Here the original read counts can be unlimited. We obtain small weighted changes at a node by allocating portions and carrying remainders forward.
* [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7) is used for the positive comparison price. [Kardeş v1, Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) gives each fixed saving under ordinary size. [Nunley, Hexagon v1, Theorem 4](https://hexagonmath.org/pdf/2612.04373v1#page=3) gives a lower budget with a doubly logarithmic loss for a different, much broader computation model. The consequence here for bounded certificates has a constant loss and an extra structural hypothesis. [Fathi v1, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) prices transcript cuts. None of those preprint claims is used to force a rank increase. The project [source ledger](https://github.com/amcnamara/research-complexity/blob/3c3dc553a562e7bea56c832a0ad5c6872886b613/metrics/2026-12-25-circuits/documents.tsv) identifies the versions.
* **Priority open.** Searched the program index and semantic history by weighted comparisons, shared heavy variables, rank certificates and clique. The independent academic lookup covered monotone thresholds, low depth, bounded reads, concentration and limited negations, including preprint and published citation and reference records where available. The local snapshot reports S2AG CS v2 of 2026-11-10, CS citation coverage from 2020, Crossref links of July 2026 and arXiv metadata through December 25. Some vectors are stale and many reference lists empty. Fathi had no local DOI match and Kardeş only a preprint match. The Hexagon identifier also names an unrelated arXiv work, so the direct Hexagon PDF is used. No priority or independent review is inferred from these searches.

**Checkpoints.** [Planted graph](https://github.com/amcnamara/research-complexity/commit/eae025702bb8e75c3e24039cf2096b9077384802), [unrestricted reuse](https://github.com/amcnamara/research-complexity/commit/96fd866b9ae2b792ba67eb70b5c0045bfaaf7d01), [exceptional sets](https://github.com/amcnamara/research-complexity/commit/a2ebe1270cba64fcb62f73ad9cbcf358f5cecf8a).

[Pivot.lean](Pivot.lean) checks residual sensitivity and simultaneous gain. [Charge.lean](Charge.lean) checks path exhaustion, the heavy round and payment without duplication over the reals. [Retained.lean](Retained.lean) checks the induction under omissions. All six checked declarations in Lean 4.19.0 printed only `propext`, `Classical.choice` and `Quot.sound`. The graph and tree constructions, simultaneous concentration, pivot assignment, potential argument, schedule interpretation and gate costs remain hand proofs. A useful independent challenge is to change the saturated vertices after each internal assignment and try to reuse one occurrence at two fresh pivots in a single gain estimate.

Python 3.14 controls include [all four-input increasing features](plant.py), [384 exact allocation paths](packing.py), [381,024 pivot assignments and 131,054 omission schedules](capacity.py), and [the old family and 46 false positives](avoid.py). They test the indicated local implications, with sample parameters and counts in each note. Replay from the checkout with the sibling Mathlib project pinned at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
d=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-hubs
for f in "$d"/*.py; do python3 -B "$f"; done
(cd lean && for f in ../"$d"/Pivot.lean ../"$d"/Retained.lean; do ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$f"; done)
sourceFile="$PWD/$d/Charge.lean"
(cd ../math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$sourceFile")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
