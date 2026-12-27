# CHECK of the capped cut, equation (5)

**Confirmed for the assigned Boolean model.** The graph admits one set $I$ of at most $`RK`$ inputs, at most $t$ per block, and a cut of size at most $`|I|-K`$. For every fixing of the other inputs the same $I$ gives at most $`2^{|I|-K}`$ output vectors.

The review covers [equation (5) and its derivation](https://github.com/amcnamara/research-complexity/blob/6a77fd1c472b5dbd5d38664a2181e9cd90818d19/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-charge-semantic/cost.md#L12-L99) and the corresponding parts of [Capped.lean](https://github.com/amcnamara/research-complexity/blob/6a77fd1c472b5dbd5d38664a2181e9cd90818d19/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-charge-semantic/Capped.lean). Both file hashes match the single `mag-charge-semantic` pin at `6a77fd1c472b5dbd5d38664a2181e9cd90818d19`. The application to exterior parity, equations (4) and (9), and any decision lower bound are outside this verdict.

Before freezing I knew the run's affine image, depth, query sharing, one-sided error and randomized De Morgan reviews. I had used certificate rerouting and knew the cuts and disjoint paths interpretation. I had no known exposure to the proof of (5). I froze tests for concentrated and overlapping losses, the base inequality, terminal conventions and the image consequence. I completed an [independent proof](independent.md), including the formal packing and image checks, before reading the parent. The two arguments share first branching vertices, the three-walk method and the same block accounting. They handle excluded sources and occupied endpoints differently.

## What could have broken the argument?

**Unused inputs and fan-out.** An unused eligible input gives the empty cut. Two eligible inputs with the same first kept vertex already give a one-vertex cut. Otherwise the $A$ eligible inputs have distinct owners. In the pinned graph, each surviving gate spends one outgoing arc before any branching surcharge, including a constant with a path to a terminal. Each eligible input spends one too. Omitting this first charge at ineligible inputs only weakens the lower count. All branching surcharges still fit. One incoming arc per designation covers repeated outputs and raw outputs without identifying their terminals. With the parent's notation,

```math
A+S'+b+r+E\le 2S'+D,\qquad
e-v\ge b-E-r-D-1\ge3A-S-4D-1.
```

Here $`S'\le S`$, $`b\ge A-D`$ and at most $E$ branching owners have more than two exits. The auxiliary dummy costs one vertex. High indegree created by following single-exit chains never enters the pin bound, which was taken on the original pruned DAG.

**Strictness and loops.** The parent may have equality with $`nN/(\ell-1)`$ even after paying for the dummy. The remaining graph has $`v'\lt e'\le N`$ because the excess is positive. Thus $`2e'N\gt2(v')^2`$ already holds. Strict entropy growth beyond the stated bound is unnecessary. A loop has two oriented traversals, each forbidding only its inverse as the next step. Three distinct equal-length walks on one ordered endpoint pair force more edges than vertices even if the endpoints coincide. The [independent count](independent.md#find-the-small-excess-subgraph) details that step.

**Replacing the dummy by real vertices.** For the selected light owners $U$, the endpoints other than the dummy cost fewer than $`|U|`$ vertices. Each actual outside branching owner hidden by the dummy costs one further cut vertex, paid for by including its distinct eligible input. A successor already in $U$ needs neither. Any path continuing inside $U$ must leave it because the circuit is acyclic and these owners are branching vertices. The resulting batch has at most $`3|U|\le9\ell`$ inputs. In my proof I removed excluded sources before following chains and avoided the dummy by making an edge with only one free target a loop. No path from a remaining source uses a removed source. Neither proof deletes a branching vertex from a previously compressed graph and assumes bounded indegree there.

**Cap and overlap.** Write $`d=t-R+1`$. In a block with $i$ used inputs the excluded count is $i$ below $d$ and $B$ otherwise. Either way the count times $d$ is at most $`Bi`$. Thus even on the last round at most $`BR(K-1)/d`$ inputs are unavailable. This is exactly the budget to apply (6) again. Only the input batches need to be disjoint. Cut sizes are subadditive, and every path must still be hit in the original graph.

[Two arithmetic tests](stress.py) spend the full exclusion budget. Both have $`K=2`$, $`D=400`$, $`B=256`$, $`\ell=n+1`$ and $`L=2^n/B`$. In the first round place $d$ inputs in each of $`R/d`$ blocks. The table tests the numerical implication from (5) to (6), independently of how a circuit realizes the first batch.

| $n$ | $S$ | $R$ | $t$ | $d$ | Excluded inputs | Left side of (6) |
|---|---|---|---|---|---|---|
| 16 | 122559 | 153 | 169 | 17 | 2304 | 65536 |
| 18 | 391359 | 171 | 171 | 1 | 43776 | 262144 |

The second row tests $`t=R`$. In each row both inequalities are equalities. For $`K=1`$, the excluded set is empty.

**Uniformity in the complement.** A product of separate image bounds would be unsound. For two two-bit inputs $`x,y`$ interpreted as integers, output $`1+x`$ when they agree and zero otherwise, using three Boolean outputs. Each fixed row or column has two possible outputs, yet the joint image has five. The pinned argument avoids this by combining actual path cuts. A difference in a terminal traces back through differing predecessors to a differing free source, including when an endpoint itself belongs to the cut. Thus the Boolean pattern on the union cut determines the whole output under each fixed complement. The [separate alphabet control](independent.md#image-of-each-fixed-complement) explains why the one-bit convention matters.

## Formal coverage and sources

I reran the pinned Lean file with warnings as errors and kernel checking. `SemanticCharge.blocked_bound` and `pack` verify the packing conditional on `single` for a fixed path relation. Their strict block bound $`\lt d+R`$ is exactly $`\le t`$. The theorem `excess` verifies arithmetic from assumed pin and owner counts. The declarations `face_cost` and `cap_contradiction` concern recovery with extra bits on a zero-based face and take a trace premise. The all-complement claim here follows from the proof above. The pinned declarations use only `propext`, `Quot.sound` and, except for `excess`, `Classical.choice`.

My [Packing.lean](Packing.lean) proves the differing-path argument from local gate behavior and combines it with the numerical and set calculations in `CappedReview.cappedImage`. The graph construction and the walk count supplying its one-batch premise remain hand proofs. The [replay instructions](independent.md#verification-boundaries) give the checks for these artifacts. To replay the assigned formal file directly from the pin, from the repository root run

```sh
rev=6a77fd1c472b5dbd5d38664a2181e9cd90818d19
src=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-charge-semantic/Capped.lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
git show "$rev:$src" | (cd lean && ~/.elan/bin/lean --stdin --trust=0 -t0 -DwarningAsError=true)
```

[Zhang, Lemmas 4.2–4.3 and Theorem 4.6](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=8) supply the closest comparison. I checked the primary text. The theorem controls total free dimension and uses edge-disjoint extractions. It gives no prescribed per-block cap. Here the crucial step is to reclassify eligible owners and keep actual cuts after each exclusion. The shared program index also surfaced work on cuts in restricted proof graphs, which I did not use. The academic graph matched [Hsieh and coauthors](https://doi.org/10.1145/3618260.3649705) under both arXiv and published identifiers. The local search used partial S2AG CS dated 2026-11-10, arXiv metadata through 2026-12-25 and the 2026-07 Crossref snapshot. Zhang's Zenodo record did not resolve there. Priority remains open.
