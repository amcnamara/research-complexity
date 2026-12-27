# Adaptive order reduces the retained state to a logarithm of the address length

[REDESIGN](../../../../../../OBLIGATIONS.md) · sb-dec27 / sb-adaptive · Candidate, 27 December 2026 · [Proof](adaptive.md) · [Lean](Scan.lean) · [Replay](replay.py)

**An exact adaptive program uses at most $`6n+4`$ states.** On two arbitrary $n$-bit addresses $`x,i`$ and a table $V$ of $`2^n`$ bits, it returns $`[x=i]V_i`$. The next wire depends only on the layer and the current state. It reads every bit once. No random bits are needed. Each mismatch is retained in the agreement flag and the scan continues through the entire input.

| Which order is allowed? | Guarantee | Peak retained bits |
|---|---|---|
| Best fixed permutation or public mixture | At least $`2/3`$ per input | $`n-2\log_2 n+O(1)`$ |
| Adaptive order, even with the table always scanned in order | Exact | At most $`\lceil\log_2(6n+4)\rceil`$ |

The first row uses the candidate [sb-permutation result, equation (1)](https://github.com/amcnamara/research-complexity/blob/238dc87b7fc611279a2c05a40566246a0113923e/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-permutation/permutation.md#model-and-answer). Both rows charge all retained control and permit free layer-dependent wiring. With input length $`N=2^n+2n`$ this gives a gap between $`\Theta(\log N)`$ bits and at most $`O(\log\log N)`$ bits.

**Mechanism.** Each address bit chooses the left or right half of the current table block. Read that bit of $i$, consume the entire left half if going right, and then compare the corresponding bit of $x$. The layer minus the number of address reads gives the next table location. Only a depth, one pending bit, agreement and the mode need to persist. For example, with $`n=3`$ and $`i=101_2`$, the complete wire sequence is

```math
i_1,\ V_0,V_1,V_2,V_3,\ x_1,\ i_2,\ x_2,\ i_3,\ V_4,\ x_3,\ V_5,V_6,V_7 .
```

The answer uses $`V_5`$. Its location is known when the layer reaches the end of the comparisons. The preceding table reads supply the delay.

**Where to check first.** Verify the pending-state residue test (2) and the exact layer of the last comparison, including the two extreme addresses. At a given seed and layer a merge forces the same set of remaining wires. The proof establishes this general fact by completing the unread bits of each input with zeros. The scan respects it. The earlier common-report simulation needs a stronger condition, namely that interval boundaries be fixed independently of the diagonal query. Every path here has at most $`n+1`$ table intervals, while the last interval alone has $`2^n`$ possible starts.

## Prior work and comparison

**Local construction.** The [two-address scan in sb-order](https://github.com/amcnamara/research-complexity/blob/dfc51c5ae1782e93f4b415b7aefcfe083a7d24fb/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-order/layout.md#adaptive-order-with-all-layers-occupied) already uses the layer to locate a dyadic block. That exact task selects one of two addresses by table parity under promised copies. The total function here must also reject unequal addresses. One pending state now schedules the matching wire of the other string after the skip, and agreement is checked exactly on that same path. The [fixed-order parent](https://github.com/amcnamara/research-complexity/blob/238dc87b7fc611279a2c05a40566246a0113923e/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-permutation/README.md) used a public color test on unequal inputs. Its finite converse and its formal coverage remain separate from this verification.

**Model.** Chen, Lyu, Tal and Wu, [ICALP 2023, Definition 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol261-icalp2023/LIPIcs.ICALP.2023.39/LIPIcs.ICALP.2023.39.pdf#page=4), use this adaptive read-once branching program model for a fixed seed. [Section 4.1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol261-icalp2023/LIPIcs.ICALP.2023.39/LIPIcs.ICALP.2023.39.pdf#page=12) uses the disjointness of variables before and after a node. The merge observation is already implicit there.

**A check on the example following Definition 6.** The [remark on pages 39:4–39:5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol261-icalp2023/LIPIcs.ICALP.2023.39/LIPIcs.ICALP.2023.39.pdf#page=5) claims that for a selector $b$ choosing equality of $x$ with $y$ or with the reversal of $y$, every input-independent order requires exponential width. For the displayed function a fixed order of width at most 16 suffices.

Read $b$ first. For length $m$, process each pair $`l\lt r=m+1-l`$ in increasing $l$ by reading $`x_l,x_r,y_l,y_r`$. Keep $b$, a running agreement bit and the two saved $x$ bits. For $`b=0`$ compare the $y$ bits with the saved pair in the given order. For $`b=1`$ compare in reverse order. Process an odd middle coordinate once at the end. These groups partition the wires and contain both possible partners for every comparison. The layer gives the location in this fixed order and the final transition can merge into two answer states. This counterexample concerns the illustrative width assertion alone. It has no bearing on the paper's pseudorandom generator theorems. The present table task gives a different separation that also allows pointwise error on the fixed-order side.

**Storage access.** Bollig's [TR07-110, Theorem 1](https://eccc.weizmann.ac.il/report/2007/110/download/#page=2) ([journal version](https://doi.org/10.1016/j.ipl.2007.11.009)) counts nodes of a read-once branching program for one address, allowing skipped variables. Her [TR14-167, Section 3, Definition 4 and discussion](https://eccc.weizmann.ac.il/report/2014/167/download/#page=5) ([journal version](https://doi.org/10.1007/s00224-015-9657-x)) discusses fixed orders splitting the address around the table. Neither statement prices peak width for a complete adaptive scan with two independently specified addresses.

**Priority.** Starting revision `77b61d695e918894382ad4a2d59d35f651d9e259`. Searched program and historical evidence, papers, formal libraries and the [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) for complete free binary decision diagrams, adaptive-order and layered read-once branching programs, direct storage access and multiplexers. Local and DOI vectors were stale. S2AG CS v2 dated 10 November 2026 has citing years from 2020, with separate arXiv 316 changes through 25 December and Crossref links from July. The ICALP DOI had 27 S2AG references and six citing matches. The two journal DOIs had zero and four citing matches respectively and no S2AG references. I found no separate arXiv edition of the ICALP paper or correction to the example in the author listings and searches checked. The comparisons use the versions linked above. Priority and independent review remain open. The adaptive proof uses no external theorem as a premise.

## Verification

Run from the root with Python 3.14, Node and Lean 4.19.0. The Lean file imports only `Std`.

```sh
dir="$PWD/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-adaptive"
python3 -B "$dir/replay.py"
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
(
  cd lean
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true --root="$dir" "$dir/Scan.lean"
)
```

* **Formal scan.** In [Scan.lean](Scan.lean), `AdaptiveScan.gate` names the wire and both successors from the length, layer and state. The positions are zero-based. `pending k` has $k$ already completed pairs, corresponding to $`P(k+1,b,e)`$ in the proof. `Path` permits only the next unread position of a field. Its three prefix counts are proof indices. The gate has no access to them. `complete` reaches counts $`n,n,2^n`$ after $`2n+2^n`$ steps for every assignment of wire values. `exact_output` proves the equality-selected answer with the binary value defined recursively by (3). `reachable`, `width` and `injective` certify the state encoding. The printed axioms are `propext` and `Quot.sound`, plus `Classical.choice` for injectivity. The separate general merge argument, fixed-order comparison and reversal counterexample are hand arguments.
* **Finite replay.** [replay.py](replay.py) checks all 16,656 inputs through $`n=3`$ and all 21,844 address pairs through $`n=7`$ with arbitrary tables by following both branches of the only relevant table read. Through $`n=14`$ it traverses all reachable states at every layer, checks both successors, tests the consumed prefixes at every merge and counts accepting paths. At $`n=14`$ it finds 34 reachable states at peak and checks 770,026 edges. Separate enumeration covers 174,760 selector and string inputs in the reversal example through length eight.

**Decision.** The linear lower bound fails in the adaptive model even under exactness. A distinct question is whether a bounded number of states can suffice with the same full-path and free-layer rules. This result establishes no lower bound for unrestricted computation.
