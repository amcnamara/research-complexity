# SCALE handback on repeated copied intervals

**Candidate.** For each fixed rational $`0\lt\mu\le1/2`$ one YES law precedes all machines and all dictionary collections. Under the exact model and powers of [the calculation](bounds.md), the mass of paths with **both** time below $`aNS`$ and fewer than $`aN/n`$ pieces on exposed submissions is at most $`2^{-\Omega(Sn)}`$. The same sufficiently small $`a`$ allows $`2^{aSn}`$ precommitted dictionaries, for each fixed polynomial size exponent. A path can choose among them retrospectively.

* [Finite price](intervals.md). Charge the selected dictionary once per packet. A word with $`p`$ pieces and $`v`$ contributing visits gives at most $`p+v`$ parts, including a possible fixed prefix. A reversed copy just changes the starting address in the opposite direction. Unexposed negatives need only their short certificates. All actual writes count in elapsed time.
* [Cubic threshold](bounds.md#limits-at-the-cubic-threshold). At $`S=n^3`$, with query length rounded down dyadically from $`S^2`$, use $`S\log S`$ in place of $`Sn`$ for the dictionary index scale and exceptional exponent. The time scale becomes $`NS\log S/n`$. This reaches the scale of the row and visit estimate. The larger dictionary collection could index every fast YES transcript separately.
* [Controls](limits.md). Agreement on the address of an earlier submission need not imply agreement on the bits it names. The label obstruction concerns independent replacements. The old positive sweep words, at their own powers, require order $`N/n`$ fixed-dictionary pieces on almost all their donors and admit that many with a suitable fixed dictionary.

## Decision boundary

The first use of determinism is the common complete configuration before inspecting the variable quarter. In the [guess-and-verify comparison](../../../../../../LITERATURE.md#what-the-recent-preprints-already-claim) a different early guess can already distinguish continuations. The initial tape and pending prefix would then have to be paid for. The [alternating example](../../../../../../BASELINE.md) can reuse information across many cuts. Here a work displacement pays for an actual crossing under a chosen shift, with pauses and the post-marker computation included. One late answer suffices.

The missing implication is that an unrestricted exact machine must either admit a suitably short local description of its exposed writes or pay enough physical time to avoid one. Many phrases do not by themselves require many moves. Similarly, an inexpensive description can refer to a string whose actual regeneration is costly. The [scale obligation](../../../../../../OBLIGATIONS.md) remains open. Even in the restricted fixed-power regime the exponent gain is only $`\mu`$. No cost for composition of two independently positioned work heads has been assumed.

## Inputs and comparison with earlier work

* [The query proof](../tape-scale-queries/queries.md) and [model comparison](../tape-scale-queries/verification.md) at `69e938735126c4e58ee2eac0151020e14805ebc2` supply the paused input and erased-buffer replay. The earlier price counted projected catalogue entries or certificate marks. The new price counts substrings split by actual writing intervals, even on exposed negative calls. [CHMY, STACS 2021, Theorem 16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=11) uses a source exponent above one half and permits arbitrary oracles of subpower query length. Here the fixed-power queries have positive exponent $`2\mu`$.
* [The row source and packet count](../tape-scale-stream/travel.md) at `f8d6801feb03ac658231f08659784d708477d615` use the matrix estimate from [Thistlethwaite](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L215-L243) and the adaptive splicing comparison with [Khanukov](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L58-L127). The rank input for both regimes is external, [Ballet et al., v2, Corollary 8.10](https://arxiv.org/pdf/1906.07456v2#page=31). The extra accounting at $`n^3`$ groups the fixed linear maps as well. The [priced-interface ceiling](../tape-window/ceiling.md) at `be8904f75b59f21cf2090cd195ea8581ce76433e` gives a separate reason to keep the ceiling for that style of argument distinct from machine time.
* [Hoobin, Puglisi and Zobel, v2](https://arxiv.org/pdf/1106.2587v2) and [Bille, Gørtz, Puglisi and Tarnow, v1](https://arxiv.org/pdf/2208.11371v1) describe relative Lempel–Ziv parsing and the use of multiple references. The [earlier sequential copying rule](https://courses.cs.duke.edu/spring03/cps296.5/papers/ziv_lempel_1977_universal_algorithm.pdf) is relevant to the history control. A single decoder with access to a previous word can follow a reference. The packet comparison needs the indicated values to survive independent choices on several different histories.

The prior program and history searches included erased queries, projection labels, dictionaries, relative parsing, string attractors and splicing. Some historical vectors were stale. The partial academic index reported S2AG CS v2 of 10 November 2026 with citing years from 2020, Crossref to arXiv from July 2026 and arXiv metadata through 25 December 2026. Its incoming and outgoing counts were 18 and 0 for arXiv `1106.2587`, 3 and 33 for `2208.11371` and 9 and 41 for the CHMY journal DOI. The conference DOI and two December deposit DOIs did not resolve there. **Priority remains open.**

## Verification

Run from the checkout root with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` as in the shared environment.

```sh
D=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-scale-copies
python3 -B "$D/replay.py"
(
  file="$PWD/$D/Intervals.lean"
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j 2 "$file"
)
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
```

[Intervals.lean](Intervals.lean) checks the intersection count, the offset identity including complement, and aggregation given the visit incidence bound. The three declarations report only `propext`, `Quot.sound` and, for the counts, `Classical.choice`. [replay.py](replay.py) checked 43,690 partition cases through length eight including 255 fully pending words, 44,024 restrictions with direction and complement, 56 failed mixed replies in a toy diagonal relation and 49 symbolic gate bounds at dyadic $`n`$ assuming the rank ceiling. These checks do not simulate the whole machine. The source construction, packet implementation, tape induction, asymptotic estimates and controls are hand arguments. No independent review is recorded here.
