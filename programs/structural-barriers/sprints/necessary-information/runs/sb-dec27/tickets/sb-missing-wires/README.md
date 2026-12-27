# When does the table scan cost only linear size?

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate · [Lower bounds](proof.md) · [Constructions](upper.md) · [Replay](#replay)

**The proposed order holds for exact computation. Public coins allow a smaller program.** With $`h=2^n`$ compute $`[x=i]V_i`$ on every pair of $n$-bit addresses and arbitrary binary table. Each seed fixes an acyclic binary program with no state outside its gates. Each path must test both addresses in full and at least $h-s$ table wires, without repetitions. Order is adaptive, with no layer or run cap. Descriptions are free. Charge all gates including terminals in the worst seed. Public coins must succeed with probability at least $2/3$ on each input fixed before the coins.

For $`0\le s\lt h`$ set $`m=\lceil\log_2(h/(s+1))\rceil`$ and let $b$ be the least nonnegative integer with $`n\le 2^b\max(1,m)`$. The bounds are uniform.

```math
N_{\rm ex}=\Theta(h(1+m)),\qquad
N_{\rm pub}=\Theta\!\left(h\left(1+\frac{m}{1+b}\right)\right).
```

In particular, take $`n=2^t`$ for integers $`t\ge2`$ and allow just $`s=h/n-1`$ omissions. Then $m=t$ and $`b=\lceil t-\log_2 t\rceil`$. **Omitting a vanishing fraction suffices for linear public size**, while exact size is of order $ht$. More generally, as $n$ grows, linear size is equivalent to $m=O(1)$ in the exact case and to $`m=O(\log n)`$ in the public case. Indeed $`b\le\lceil\log_2 n\rceil`$, and when $`m=O(\log n)`$ we have $`\max(1,m)\le\sqrt n`$ eventually, so $`b\ge(\log_2 n)/2`$. At $s=0$ both costs are of order $hn$.

## What changes

* Exactness lets us cross two histories entering a gate with the same continuation. Before their requested cells are tested, diagonal indices must agree on every address position touched in either word. This controls how many indices can share a gate. A matching scan omits the rest of the target's aligned block.
* Public coins let the first address select a small set while the program scans rejected sets. A prefix tree for the selected set reads the second address. Two parity bits check equality even when the tree redirects a path. A mismatch that passes both checks accounts for the error.
* For the converse, replace depth by the size of the union of all possible pasts. A path misses at most $s$ ranks. At a merge a requested bit can join the union even if the path never tests it. Charge such predictions at their selected exits. Pair the remaining skipped cases by flipping the requested bit.

The [complete-path result](https://github.com/amcnamara/research-complexity/blob/8c61a8bf3b4c2cc637095175e7dee7a7086d6813/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layer-slack/proof.md) supplies the multiscale comparison and prediction methods. The [intermediate-layer result](https://github.com/amcnamara/research-complexity/blob/b09b3b8ec645d00fb593d9aa260c635a16fb4643/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/jump_budget.md) varies the number of physical layers and bounds peak width under full coverage and a run cap. Here the allowed omissions change the total number of gates. The bound covers arbitrary read-once schedules under the stated coverage rule. Removing the read restriction or transferring the cost to unrestricted computation remains open. No complexity class consequence follows.

## Replay

From the checkout root run

```sh
d=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires
python3 -B "$d/merges.py"
python3 -B "$d/diagrams.py"
sh "$d/verify.sh"
```

[Merge controls](merges.py) exhibit different depths at one gate and distinct past sets at equal depth at another. On all 256 inputs at $n=2,s=1$ the exact graph queried the target 64 times and skipped it 192 times. A blind graph always skipped it. Across both phases on the blind graph's 64 diagonal inputs, 96 omissions entered a selected mask and 32 remained unassigned. Two exact seeds and one blind seed obtained minimum success $2/3$.

[Compiled gates](diagrams.py) passed structural checks on all reachable paths. The 133,136 deterministic executions include exhaustive inputs and allowances through $n=3$ and samples through $n=10$. All 1,052,672 public executions at $n=2,3$ over inputs and mask pairs queried the target. The maximum error on a fixed input was $1/4$. Samples at $n=4,8,10,12$ also test multiple stages and redirection. These are small component tests of the public algorithm. They use the actual largest leaf to set the allowance and sometimes shorter trial lists. The large parameter regime in the proof is analytical.

[Lean replay](verify.sh) passed with Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors. The script builds five pinned dependencies and fourteen ticket modules in a temporary directory. Set `MATH_PACKAGES` to an absolute path to override `../math/.lake/packages`. Printed dependencies were confined to `propext`, `Classical.choice` and `Quot.sound`.

| Files | What Lean checks |
|---|---|
| [Paths](Paths.lean), [Merging](Merging.lean), [ExactPrices](ExactPrices.lean) | Diagonal path interface, common bits from agreement under all suffix completions, capacity and the first $2m$ address queries in the exact case. Wire types use the [pinned definitions](https://github.com/amcnamara/research-complexity/blob/baafb0a7a88536c643a2e229730a9315e2312640/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-width/ReadOnce.lean). |
| [Gaps](Gaps.lean), [ScaleUses](ScaleUses.lean), [Direct](Direct.lean), [SparseTrace](SparseTrace.lean) | Surviving offsets, uses of an endpoint, direct charges and inequality (3) of the proof. Weights are scaled by $h$. |
| [Grid](Grid.lean), [Forecast](Forecast.lean), [Score](Score.lean) | At most one assignment per index, lost phases, replay for a fixed proposed exit, stability of skipped assignments under a flip and the sum over all phases. |
| [Lower](Lower.lean), [Uniform](Uniform.lean) | From the path interface, `Paths.public` proves $`(1+b+m)h\le6003(1+b)N`$ for one seed with average diagonal success at least $2/3$. With exact diagonal outputs and the prefix interface, `Paths.deterministic` proves $`(1+m)h\le6003N`$. |
| [Blocks](Blocks.lean), [Buckets](Buckets.lean) | Exact scan membership, no repetitions, length, inventory, public stage and bit budgets, final child fraction and leaf bound given shrinkage. |

**Formal boundary.** The passage from the graph to [Paths](Paths.lean) and [Prefixes](ExactPrices.lean) is by hand. For the interface, put each terminal at $L=h+2n$ and give it the full table set. Moving the last rank preserves the number of holes. The remaining number of cells outside the union at rank $a$ is at most $L-a$, so (2) still holds. Reuse one such terminal as the endpoint beyond $L$. Values at holes can be set to the root. The `prior` field follows by keeping every prior answer fixed. The `later` field uses suffix avoidance of the union. The `same` field uses the actual past wires for each prefix separately and exactness on unequal pairs. Choosing a good seed by averaging, compiling the upper programs, the combinatorics of the child sets and the probabilistic equality test are also hand steps. Independent review is pending. The most sensitive checks are the suffix comparison on mixed inputs, the conditioning for a proposed exit and the shared scan after redirection.

## Source comparison

* Wegener, [Chapter 6, Definition 6.1.1](https://epubs.siam.org/doi/abs/10.1137/1.9780898719789.ch6) permits one or zero tests per variable on a path. Its path realizability observation supports the concatenation argument. The ticket adds two coverage requirements. I could verify the chapter preview. For the completion result in Lemma 6.2.2 I rely on the explicit attribution in Amarilli, Capelli, Monet and Senellart [Definition 8.1 and Lemma 8.4](https://pierre.senellart.com/publications/amarilli2019connecting.pdf#page=47). They give a general completion overhead of at most one plus the variable count for nondeterministic free diagrams. This estimate alone loses the dependence on $s$.
* The [earlier comparison](https://github.com/amcnamara/research-complexity/blob/eda226422d428139976991bdf2aaa2f9cef40f40/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-path-intervals/README.md) points to Bollig [TR07-110, Definition 2 and Theorem 1](https://eccc.weizmann.ac.il/report/2007/110/download/#page=2) ([journal](https://doi.org/10.1016/j.ipl.2007.11.009)). Direct storage access has one address and exact size $2h+1$ with omissions allowed. Reading the address and just its target realizes that bound. Our endpoint $s=h-1$ also allows just one table read but requires two addresses and an equality test. Bollig and Wegener [TR99-048, Theorem 2](https://eccc.weizmann.ac.il/report/1999/048/download/#page=5) ([journal](https://doi.org/10.1006/jcss.2000.1733)) give order $`h^2/\log_2 h`$ for complete quasi-reduced ordered direct storage, with one common order. Here the address can choose which table block to skip or visit first.
* The two public checks are the standard inner product protocol in [Roughgarden, Theorem 3.1](https://theory.stanford.edu/~tim/w15/l/w15.pdf#page=44). The coverage and gate accounting are additional. Nayak [v3, Theorem 2.3](https://arxiv.org/pdf/quant-ph/9904093v3#page=2) prices random access encodings. In our converse distinct proposed exits can use different outside bits. The proof uses the [exit score lemma](https://github.com/amcnamara/research-complexity/blob/8c61a8bf3b4c2cc637095175e7dee7a7086d6813/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layer-slack/Mask.lean).

**Priority is unresolved.** Starting revision `2595a8fb1d61518078b1fcc7cf44b41b1389c973`. I searched the program records, libraries, semantic index, [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) and external literature for complete or partially read free diagrams, omitted wires, multiplexer, direct storage, randomized branching programs, quasi-reduction, smoothing and equality fingerprints. Local and DOI vectors were stale. The S2AG CS v2 snapshot of 10 November 2026 covers citing works from 2020. The arXiv 316 supplement ran through 25 December with Crossref links from July. Reference and citing counts were 0 and 90 for the book, 0 and 0 for direct storage and 0 and 2 for the ordered bound. The chapter identifier was unmatched. The completion [preprint](https://arxiv.org/abs/1811.02944) and [journal](https://doi.org/10.1007/s00224-019-09930-2) returned 0 and 35 ([title correction](https://doi.org/10.1007/s00224-020-09971-y)). The encoding paper and its [conference version](https://doi.org/10.1109/SFFCS.1999.814608) returned 0 and 70. I used report versions for the older storage theorems, including indexed PDF text for TR07-110 when the download failed. Missing historical edges, unmatched versions and the limited book preview leave coverage gaps.
