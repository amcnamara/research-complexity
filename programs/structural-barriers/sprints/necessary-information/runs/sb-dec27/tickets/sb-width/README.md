# Exact adaptive access requires linear width in the address length

[REDESIGN](../../../../../../OBLIGATIONS.md) · sb-dec27 / sb-width · Candidate, 27 December 2026 · [Proof](width.md) · [Machine](ReadOnce.lean) · [Lower bound](Width.lean) · [Replay](replay.py)

**No constant width suffices.** Given two arbitrary $n$-bit addresses $`x,i`$ and an arbitrary table of $`2^n`$ bits, compute $`[x=i]V_i`$ exactly. A deterministic program must read one fresh bit per layer until it has read them all. The layer is free, and all state and control count. Even allowing the next wire in any field to depend on earlier answers, the minimum width satisfies

```math
n-\lceil\log_2 n\rceil\le W_*\le 6n+4\qquad(n\ge1).
```

The optimal retained cost is $`\log_2 n+O(1)`$ bits. The [pinned upper bound](https://github.com/amcnamara/research-complexity/blob/efed0836d760da8d2e23002878329ee6597da2ae/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-adaptive/adaptive.md) uses the layer to locate the next cell in a fixed table order. Allowing the program to permute the table adaptively cannot improve the asymptotic cost.

## Why a layer must be wide

A program could spend many layers reading table bits before touching the next address position. It could even read all cells consistent with the address bits so far. At that point it must still be able to answer every compatible request. For each node and touched restriction this prescribes a whole subcube of the table.

Count such agreements over all nodes to choose **one table** avoiding early coverage in a narrow program. With this table, take the first layer at which some diagonal input has touched $d$ positions in either address copy. That input and each single flip of a touched position in both copies must occupy $`d+1`$ distinct states simultaneously. This argument uses no bound on the number of ways to schedule a scan. See [the finite alternative and choice of depth](width.md#simultaneous-occupancy-at-the-first-layer-reaching-the-threshold).

**First review target.** Check the completion at a merge when only one copy of a differing bit has been read. The second history may be inconsistent after the completion. Its required answer is then zero. Also check that the union bound uses unconditional agreement with prescribed entries, even when those very entries influenced the order. An arbitrary fixed table can fail the separation test.

## Comparison and priority

* Chen, Lyu, Tal and Wu, [ICALP 2023, Definition 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol261-icalp2023/LIPIcs.ICALP.2023.39/LIPIcs.ICALP.2023.39.pdf#page=4), give the same full adaptive read-once model. Their [Section 4.1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol261-icalp2023/LIPIcs.ICALP.2023.39/LIPIcs.ICALP.2023.39.pdf#page=12) uses the disjointness of variables before and after a node. The common read set is a known property here.
* The folklore mixed-function argument in [Jukna, Lemma 16.1 and Claim 16.2](https://web.vu.lt/mif/s.jukna/boolean/bool-V7.pdf#page=455) separates paths by requiring all distinct assignments on each subset of a given size to induce different subfunctions. For any size at least two up to the input length, take a subset containing $`x_1,i_1`$. Setting them to opposite values in either order gives the same constant zero. Here we separate selected diagonal histories at a common layer by counting touched positions and choosing the table.
* Bollig, [TR07-110, Theorem 1](https://eccc.weizmann.ac.il/report/2007/110/download/#page=2) ([journal](https://doi.org/10.1016/j.ipl.2007.11.009)), counts nodes for direct storage access with one address and optional reads. Her [TR14-167, Section 3, Definition 4 and discussion](https://eccc.weizmann.ac.il/report/2014/167/download/#page=5) ([journal](https://doi.org/10.1007/s00224-015-9657-x)) compares fixed variable orders for that multiplexer. Neither statement supplies the peak width lower bound for all adaptive full reads here.

Starting revision `844b19230dfa5eaf612e923bac3e5bb5f5dfc65e`. The search covered local program and historical evidence, papers, formal libraries, the [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) and external sources. Terms included adaptive and ordered read-once programs, complete paths, free binary decision diagrams, direct storage access, multiplexers and mixed functions. Local and DOI vectors were stale. The S2AG CS v2 snapshot of 10 November 2026 has citing years from 2020. Separate arXiv 316 changes ran through 25 December and Crossref links were from July. The ICALP DOI had 27 references and six citing matches. The two journal DOIs had no references and respectively zero and four citing matches in S2AG. Separate arXiv editions were unresolved. This coverage leaves priority open. The lower bound uses no literature result as a premise.

## Verification

[ReadOnce.lean](ReadOnce.lean) defines the full input type, gates and `Machine.Valid`. The only requirements on the runs are freshness, completion and correctness on every assignment. Layer-specific states can be labelled from a common finite set by padding to the maximum width. The final answer is a function of the terminal label. History sets are proof objects. Gates see only the layer, state and queried bit when taking a transition.

[Width.lean](Width.lean) proves `FullRead.Machine.alternative` and `FullRead.Machine.linear_width`. The formal proof goes directly from a merge to a prediction. For each compatible address, use a diagonal suffix with just its target cell possibly nonzero. The other history shows the response is unchanged if that cell is set to zero. Thus the node with a zero table suffix predicts every entry on this subcube. If too few states are available, such predictions must cover all tables. Counting functions gives (4) of the [hand proof](width.md) and the numerical lower bound. Both theorems print only `propext`, `Classical.choice` and `Quot.sound`. The [parent scan](https://github.com/amcnamara/research-complexity/blob/efed0836d760da8d2e23002878329ee6597da2ae/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-adaptive/README.md#verification) was replayed separately. The match of its encoding to this model and the asymptotic interpretation are hand deductions.

[replay.py](replay.py) builds decision trees, merges identical suffixes within layers, then checks every input through $`n=3`$ (16,656 in total). The first cell chooses whether to finish the table immediately. Otherwise an address bit chooses between paired and separate reads, and the second address rotates the remaining cells. The test checks exact output, freshness, common read sets, compatible-cell predictions, counts and simultaneous occupancy.

At $`n=3`$ there are 15 read orders and 21 nodes merging different diagonal restrictions. All 256 table and depth pairs avoiding coverage through that depth separate the witness and its neighbors. In 128 of them the neighbors and witness have different touched sets. There are 168 collisions among the other pairs. For example, on the all-ones table, addresses zero and one merge after the first comparison and still agree in state at the first layer reaching depth two. Equation (5) is also checked with integers through $`n=4096`$. These examples test the proof mechanism. They give no estimate of the optimal finite constants.

Run from the repository root with Python 3.14, Node 25 and the pinned Lean 4.19.0 toolchain. The imports use the built Mathlib checkout in `../math/.lake/packages/mathlib` at `c44e0c8ee63ca166450922a373c7409c5d26b00b` and its dependencies.

```sh
dir="$PWD/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-width"
python3 -B "$dir/replay.py"
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
(
  set -e
  obj="$(mktemp -d)"
  trap 'for f in "$obj/ReadOnce.olean" "$obj/Width.olean"; do [ ! -f "$f" ] || unlink "$f"; done; rmdir "$obj"' EXIT
  export LEAN_PATH="$obj:$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean
  for f in ReadOnce Width
  do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true --root="$dir" -o "$obj/$f.olean" "$dir/$f.lean"
  done
)
```

**Decision.** Stop the constant-width search for this exact model. Independent review remains open. The argument requires correctness of both completions at a fixed machine, which pointwise randomized correctness does not guarantee. A separate question is whether bounded error permits constant width with public coins. There is no conclusion for arbitrary implementations or complexity classes.
