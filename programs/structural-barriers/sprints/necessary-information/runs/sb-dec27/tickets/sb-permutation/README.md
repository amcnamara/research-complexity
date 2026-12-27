# A total stream that remains costly under reordering

[REDESIGN](../../../../../../OBLIGATIONS.md) · sb-dec27 / sb-permutation · Candidate, 27 December 2026 · [Proof](permutation.md) · [Exact tests](replay.py) · [Lean](Intervals.lean)

**Both order models cost $`n-2\log_2 n+O(1)`$ bits.** Read all bits of $`x,i\in\{0,1\}^n`$ and an arbitrary $`2^n`$-bit table $V$ once. Output $`[x=i]V_i`$ on every input with probability at least $`2/3`$. The order can depend on length and public randomness, with inputs fixed before the coins. Layer, order and coins are free. Count all retained state and control on every path.

| Order constraint | Optimal state bits |
|---|---|
| Original $`x,V,i`$ | $`n-\log_2 n+O(1)`$ |
| Best fixed permutation using at most $K$ table intervals | $`n-\log_2 n-\log_2 K+O(1)`$ |
| Public mixture with at most $K$ table intervals in expectation | $`n-\log_2 n-\log_2 K+O(1)`$ |

A table interval is a maximal run of table bits. There are at most $`2n+1`$, so the last two bounds agree uniformly for $`1\le K\le2n+1`$. The extra saving from reordering is $`\log_2 n+O(1)`$ bits. The obstruction remains logarithmic in the total length $`N=2^n+2n`$, even though one public bit suffices at every split of the original order.

**Why the number of intervals matters.** A table interval acts on each possible entering state. Save that map for every interval. Someone who knows the common diagonal address can now simulate every address read and recover any table bit from the same report. Conversely, a radius-one partition of part of the address lets a fixed order use the second copy to identify the right interval one bit at a time. Its position in the order supplies information that the state would otherwise have to carry. The supervisor proposed the partition and the interval test. Equations (2)–(4) of the proof use all the maps together and average a linear bound over seeds.

**Review first.** Check that no query information enters the saved report and that the encoder charges every entering state. For the upper bound, check when the stored center can be overwritten, including the case of no discrepancy. The first draft put the last two turns next to each other, which merged them into one maximal interval. [The correction](https://github.com/amcnamara/research-complexity/commit/e6cfb7bbe360864396d9f06cd40bb4cdab6b8eb4) moves one already required middle bit of $i$ between them when the head is nonempty. This makes the interval count exact without extra state.

## What changes across models

**Separate cuts.** The source [sb-random-cover, comparison and equation (7)](https://github.com/amcnamara/research-complexity/blob/189b86e5dfcbbd1bf0571d997693b8305ea1e90b/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-cover/comparison.md) uses a different sender label at each split. During $x$ compare its known prefix with the corresponding prefix of $i$ and check the rest locally. During $V$ send a color of $x$, replacing it by a null label if its table cell has already been read and is zero. Compare with $i$ and check the cell locally if still unread. During $i$ send a color of the remaining suffix of $x$, using null if the prefixes differ or the cell is zero. In each case the receiver tests equality plus the local condition.

For example, pad the label alphabet to even size, use a public uniformly balanced binary coloring and accept a color match satisfying the condition with independent probability $`2/3`$. Distinct labels collide with probability below $`1/2`$. The [source proof](https://github.com/amcnamara/research-complexity/blob/189b86e5dfcbbd1bf0571d997693b8305ea1e90b/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-cover/proof.md#separate-protocols) also gives a finite fair-bit version. A prefix containing any essential variable requires at least one bit, since varying it can change the answer with the entire suffix fixed. Thus minimizing the maximum separate cut cost over fixed orders gives one bit. This does not assert that each reordered cut stays cheap.

**Earlier layout.** [sb-order, fixed and adaptive schedules](https://github.com/amcnamara/research-complexity/blob/dfc51c5ae1782e93f4b415b7aefcfe083a7d24fb/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-order/layout.md) treats exact deterministic recovery of one of two addresses chosen by table parity. The addresses are promised copies in a designated row, with arbitrary completions off the promise. Its fixed-order bounds range from $`2n-4\log_2 n-O(1)`$ to $`2n-2\log_2 n+O(1)`$. Its longest interval can be chosen first and the addresses then restricted there. Here the diagonal is only a lower-bound distribution. Unequal addresses must return zero up to pointwise error. Public random order forbids choosing that distribution after the seed. The source's adaptive scan chooses the next wire from the data and current state, a freedom outside (1).

**A failed shortcut.** At $`n=3`$, choose one of four disjoint address pairs uniformly. Read its two table bits first and forget them. Alternate the six address bits with the six other table cells, saving those twelve bits. Answer exactly unless the address is in the forgotten pair, in which case return zero. Every input has success at least $`3/4`$, yet the unique longest interval has zero diagonal bias on a uniform table at every seed. One cannot demand the full success guarantee on an interval selected this way.

## Prior work and scope

* **Transition tables.** Arunachalam and Podder, [v2, Fact 4.4 and Corollary 4.6](https://arxiv.org/pdf/2005.04068v2#page=16), [ITCS 2021, Fact 8 and Corollary 9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol185-itcs2021/LIPIcs.ITCS.2021.61/LIPIcs.ITCS.2021.61.pdf#page=14), give the deterministic simulation by sending a memoryless player's transition table and include Index. One stationary function on $s$-bit messages costs $`s2^s`$ bits to describe. Here the free layer permits a different map in every interval. Their simulation idea costs $`Js2^s`$ at a fixed seed with $J$ intervals.
* **Random access.** [Nayak, v3, Theorem 2.3](https://arxiv.org/pdf/quant-ph/9904093v3#page=2) gives the binary entropy lower bound for random access coding. The fixed-seed squared bias estimate follows the parent [equation (4)](https://github.com/amcnamara/research-complexity/blob/189b86e5dfcbbd1bf0571d997693b8305ea1e90b/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-cover/proof.md#a-lower-bound-against-every-chain). We prove the estimate used here directly, allowing the report alphabet size to vary with the public order.
* **Storage and addressing.** Bollig, [ECCC TR14-167, Section 3, Definition 4 and following discussion](https://eccc.weizmann.ac.il/report/2014/167/download/#page=5) ([journal version](https://doi.org/10.1007/s00224-015-9657-x)), describes the prefix, table and suffix order with width $`O(h/\log h)`$ for an ordinary multiplexer on $h$ data cells. It has a single address. [Hamming, 1950, pages 150–152](https://zoo.cs.yale.edu/classes/cs323/doc/Hamming.pdf#page=4) supplies the classical partition via the position of the unique mismatch. Here the second string gives a second copy of the address **only on the diagonal**. We inspect the two strings once each and pay for the randomized equality check.
* **Communication and streaming.** Du, Mitzenmacher, Woodruff and Yang, [Theory of Computing 2023, Theorem 4.1](https://theoryofcomputing.org/articles/v019a010/v019a010.pdf#page=12) and [Theorem 5.7](https://theoryofcomputing.org/articles/v019a010/v019a010.pdf#page=15), treat deterministic symmetric inputs and distributional success under a product law, respectively. The present function distinguishes positions. Pointwise success permits testing correlated copies. Choosing the bit order before the input still leaves a cost for maintaining one state.

**Search limits.** Starting revision `ad702be9e1fd3e2f275d69a0d7feb92ec50c3676`. Searched program and historical evidence, public papers, formal libraries, primary sources and the [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) under evolving state, oblivious branching programs, variable order, direct storage access, repeated addresses, streaming cuts, memoryless communication, random access codes and perfect binary codes. Local and DOI vectors were stale. The S2AG CS v2 snapshot of 10 November 2026 has a citing-year floor of 2020, with separate arXiv 316 updates through 25 December and July 2026 Crossref links. Citation and reference lookups gave 44 S2AG references and two citing matches for the memoryless preprint, with no conference DOI match. The random access preprint and conference DOI each gave 70 citing matches. The streaming preprint and conference DOI each gave two, and the journal DOI none. The Hamming and Bollig articles gave 674 and four respectively. These last searches had no outgoing S2AG references. I checked the primary statements above and sampled the citation matches. The proof derives all needed estimates directly.

## Verification and next decision

[Python](replay.py) uses one packed state, two mode bits and two color bits included. It checks the following.

* All 32,907 heads through dimension 15 at Hamming lengths. All 2,101,248 input and seed combinations for the tiny parameter triples $`(n,\ell,r)=(2,0,1),(3,1,0),(3,0,1)`$ give worst error $`1/4`$. These triples test the code paths before the asymptotic parameter choice.
* All 65,985 integer interval budgets for $`8\le n\le256`$ pass the storage inequalities. Ten layouts give 20,107 diagonal runs, using address bit planes at lengths eight and nine and a seeded sample at length sixteen. The largest eight-bit layout also checks all 65,536 address pairs on an all-ones table with a fixed tape.
* For each of the 40,320 permutations at $`n=2`$, test one seeded two-state machine on every table and diagonal address. Replay of its interval maps agrees with direct execution. This exhausts the orders, with a sample of machines. A separate check runs the moving longest-interval example on all 16,384 inputs.

[Lean](Intervals.lean) allows each table stretch to see the entire table and each intervening address stretch to see the entire diagonal address. `IntervalRead.replay_read` is definitional. `IntervalRead.fixed` verifies the report cost and linear score estimate using `TableChoice.energy`. `IntervalRead.mixture` derives the lower bound in cardinalities from pointwise diagonal success under arbitrary normalized nonnegative weights on a finite seed set. Finite input and state sets permit grouping public tapes by their deterministic machines. The latter two theorems report only `propext`, `Classical.choice` and `Quot.sound`. Grouping the individual bit transitions and tapes, the translation to bits and the full construction remain hand proofs.

From the repository root use Python 3.14, Node and Lean 4.19.0 with the compiled sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
dir="$PWD/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-permutation"
python3 -B "$dir/replay.py"
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
(
  set -e
  obj="$(mktemp -d)"
  trap 'for f in "$obj/Choice.lean" "$obj/Choice.olean"; do [ ! -f "$f" ] || unlink "$f"; done; rmdir "$obj"' EXIT
  git show 558727e7d40f1b3c4dd4248b03ce48a6d1459e49:programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-coins/Choice.lean > "$obj/Choice.lean"
  export LEAN_PATH="$obj:$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true --root="$obj" -o "$obj/Choice.olean" "$obj/Choice.lean"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true --root="$dir" "$dir/Intervals.lean"
)
```

**Decision.** The proposed price holds for the two stated freedoms, pending independent review. Priority is unresolved. A distinct test would require exact answers on the total domain and ask whether the second logarithmic saving survives the need to reject every unequal pair. This argument gives no lower bound for orders chosen from data or for unrestricted computation.
